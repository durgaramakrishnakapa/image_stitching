import cv2
import torch
import kornia.feature as KF
import numpy as np
import matplotlib.pyplot as plt
from itertools import combinations
import ssl

# Fix SSL certificate verification issue
ssl._create_default_https_context = ssl._create_unverified_context

#image_paths = ["images/mo1.jpeg", "images/mo2.jpeg"]
#image_paths = ["images/image1.jpeg", "images/image2.jpeg"]
image_paths = ["images/img1.jpeg", "images/img2.jpeg", "images/img3.jpeg", "images/img4.jpeg"]
#image_paths = ["images/n1.jpg", "images/n2.jpg", "images/n3.jpg", "images/n4.jpg"]
images_color = []
images_gray = []

for path in image_paths:
    img_color = cv2.imread(path)
    img_gray = cv2.cvtColor(img_color, cv2.COLOR_BGR2GRAY)
    images_color.append(img_color)
    images_gray.append(img_gray)

n = len(images_color)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
loftr = KF.LoFTR(pretrained="outdoor").to(device).eval()

def compute_homography(imgA_gray, imgB_gray):
    # Convert to tensor
    tA = torch.from_numpy(imgA_gray).float().unsqueeze(0).unsqueeze(0)/255.
    tB = torch.from_numpy(imgB_gray).float().unsqueeze(0).unsqueeze(0)/255.

    tA = tA.to(device)
    tB = tB.to(device)

    with torch.no_grad():
        out = loftr({"image0": tA, "image1": tB})

    mkpts0 = out["keypoints0"].cpu().numpy()
    mkpts1 = out["keypoints1"].cpu().numpy()
    conf = out["confidence"].cpu().numpy()

    # Filter confidence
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




edges = {}
threshold = 0.5

for i, j in combinations(range(n), 2):
    print(f"Matching {i} - {j}")
    H, ratio = compute_homography(images_gray[i], images_gray[j])
    print("Inlier ratio:", ratio)

    if ratio > threshold:
        edges[(i, j)] = H
        edges[(j, i)] = np.linalg.inv(H)




connections = {i:0 for i in range(n)}
for (i, j) in edges:
    connections[i] += 1

ref = max(connections, key=connections.get)
print("Reference image:", ref)







global_H = {ref: np.eye(3)}

for i in range(n):
    if i == ref:
        continue

    if (i, ref) in edges:
        global_H[i] = edges[(i, ref)]

    elif (ref, i) in edges:
        global_H[i] = np.linalg.inv(edges[(ref, i)])

    else:
        print(f"No direct connection between {i} and {ref}")







# --------------------------------------------------
# Compute canvas size
# --------------------------------------------------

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



def multiband_blend(img1, img2, mask, levels=5):
    img1 = img1.astype(np.float32)
    img2 = img2.astype(np.float32)
    mask = mask.astype(np.float32)

    gp_mask = [mask]
    for i in range(levels):
        mask = cv2.pyrDown(mask)
        gp_mask.append(mask)

    gp_img1 = [img1]
    gp_img2 = [img2]

    for i in range(levels):
        img1 = cv2.pyrDown(img1)
        img2 = cv2.pyrDown(img2)
        gp_img1.append(img1)
        gp_img2.append(img2)

    lp_img1 = [gp_img1[-1]]
    lp_img2 = [gp_img2[-1]]

    for i in range(levels, 0, -1):
        size = (gp_img1[i-1].shape[1], gp_img1[i-1].shape[0])
        L1 = gp_img1[i-1] - cv2.pyrUp(gp_img1[i], dstsize=size)
        L2 = gp_img2[i-1] - cv2.pyrUp(gp_img2[i], dstsize=size)
        lp_img1.append(L1)
        lp_img2.append(L2)

    LS = []
    for l1, l2, gm in zip(lp_img1, lp_img2, gp_mask[::-1]):
        gm = cv2.resize(gm, (l1.shape[1], l1.shape[0]))
        blended = l1 * gm[...,None] + l2 * (1 - gm[...,None])
        LS.append(blended)

    result = LS[0]
    for i in range(1, len(LS)):
        size = (LS[i].shape[1], LS[i].shape[0])
        result = cv2.pyrUp(result, dstsize=size) + LS[i]

    return np.clip(result, 0, 255).astype(np.uint8)

warped_images = []

for i in range(n):
    H_trans = np.array([[1,0,translation[0]],
                        [0,1,translation[1]],
                        [0,0,1]])

    warped = cv2.warpPerspective(
        images_color[i],
        H_trans @ global_H[i],
        (canvas_width, canvas_height)
    )

    warped_images.append(warped)


# --------------------------------------------------

final = np.zeros((canvas_height, canvas_width, 3), dtype=np.uint8)

for warped in warped_images:
    mask = (warped.sum(axis=2) > 0)
    final[mask] = warped[mask]





plt.figure(figsize=(15,10))
plt.imshow(cv2.cvtColor(final, cv2.COLOR_BGR2RGB))
plt.axis("off")
plt.title("4-Image Stitched Output")
plt.show()


