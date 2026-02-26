from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import cv2
import torch
import kornia.feature as KF
import numpy as np
from itertools import combinations
import io
import ssl
from typing import List

# Fix SSL certificate verification issue
ssl._create_default_https_context = ssl._create_unverified_context

app = FastAPI(title="Image Stitching API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
loftr = KF.LoFTR(pretrained="outdoor").to(device).eval()

def compute_homography(imgA_gray, imgB_gray):
    tA = torch.from_numpy(imgA_gray).float().unsqueeze(0).unsqueeze(0)/255.
    tB = torch.from_numpy(imgB_gray).float().unsqueeze(0).unsqueeze(0)/255.

    tA = tA.to(device)
    tB = tB.to(device)

    with torch.no_grad():
        out = loftr({"image0": tA, "image1": tB})

    mkpts0 = out["keypoints0"].cpu().numpy()
    mkpts1 = out["keypoints1"].cpu().numpy()
    conf = out["confidence"].cpu().numpy()

    mask = conf > 0.5
    mkpts0 = mkpts0[mask]
    mkpts1 = mkpts1[mask]

    if len(mkpts0) < 10:
        return None, 0

    H, inliers = cv2.findHomography(mkpts0, mkpts1, cv2.RANSAC, 5.0)

    if H is None:
        return None, 0

    inlier_ratio = inliers.sum() / len(mkpts0)
    return H, inlier_ratio

def stitch_images(images_color, images_gray):
    n = len(images_color)
    edges = {}
    threshold = 0.5

    for i, j in combinations(range(n), 2):
        H, ratio = compute_homography(images_gray[i], images_gray[j])
        if ratio > threshold:
            edges[(i, j)] = H
            edges[(j, i)] = np.linalg.inv(H)

    connections = {i:0 for i in range(n)}
    for (i, j) in edges:
        connections[i] += 1

    ref = max(connections, key=connections.get)

    global_H = {ref: np.eye(3)}

    for i in range(n):
        if i == ref:
            continue
        if (i, ref) in edges:
            global_H[i] = edges[(i, ref)]
        elif (ref, i) in edges:
            global_H[i] = np.linalg.inv(edges[(ref, i)])

    all_corners = []
    for i in range(n):
        h, w = images_color[i].shape[:2]
        corners = np.float32([[0,0],[0,h],[w,h],[w,0]]).reshape(-1,1,2)
        transformed = cv2.perspectiveTransform(corners, global_H[i])
        all_corners.append(transformed)

    all_corners = np.concatenate(all_corners, axis=0)
    [x_min, y_min] = np.int32(all_corners.min(axis=0).ravel() - 0.5)
    [x_max, y_max] = np.int32(all_corners.max(axis=0).ravel() + 0.5)

    translation = [-x_min, -y_min]
    canvas_width = x_max - x_min
    canvas_height = y_max - y_min

    final = np.zeros((canvas_height, canvas_width, 3), dtype=np.uint8)

    for i in range(n):
        H_trans = np.array([[1,0,translation[0]],
                            [0,1,translation[1]],
                            [0,0,1]])
        warped = cv2.warpPerspective(
            images_color[i],
            H_trans @ global_H[i],
            (canvas_width, canvas_height)
        )
        mask = (warped.sum(axis=2) > 0)
        final[mask] = warped[mask]

    return final

@app.post("/stitch")
async def stitch(images: List[UploadFile] = File(...)):
    try:
        if len(images) < 2:
            raise HTTPException(status_code=400, detail="At least 2 images required")

        images_color = []
        images_gray = []

        for file in images:
            contents = await file.read()
            img_bytes = np.frombuffer(contents, np.uint8)
            img_color = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)
            
            if img_color is None:
                raise HTTPException(status_code=400, detail=f"Invalid image: {file.filename}")
            
            img_gray = cv2.cvtColor(img_color, cv2.COLOR_BGR2GRAY)
            images_color.append(img_color)
            images_gray.append(img_gray)

        result = stitch_images(images_color, images_gray)
        
        _, buffer = cv2.imencode('.jpg', result)
        io_buf = io.BytesIO(buffer.tobytes())
        io_buf.seek(0)

        return StreamingResponse(io_buf, media_type="image/jpeg")

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Image Stitching API", "status": "running"}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5001)
