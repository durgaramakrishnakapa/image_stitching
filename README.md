# 🖼️ Image Stitching Application

Create beautiful panoramas from multiple images using AI-powered feature matching.

---

## 🎯 What Does This Do?

This application takes multiple overlapping photos and combines them into one wide panoramic image automatically.

---

## �️ Tech Stack

- **Backend**: FastAPI + Python
- **Frontend**: React.js
- **AI Model**: LoFTR (Deep Learning Feature Matcher)
- **Libraries**: OpenCV, PyTorch, Kornia

---

## 🚀 Quick Start

### Backend Setup
```bash
pip install -r requirements.txt
python backend.py
```
Server runs on http://localhost:3000

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

---

## 🔬 How It Works (Simple Explanation)

### Step 1: Load Images
The app loads your images (like img1.jpeg, img2.jpeg, img3.jpeg, img4.jpeg) and converts them to grayscale for processing.

### Step 2: Find Matching Points
Using LoFTR (a smart AI model), the app finds matching points between overlapping images. For example, if img1.jpeg and img2.jpeg both show the same tree, LoFTR finds that tree in both images.

### Step 3: Calculate Homography
**What is Homography?** It's a mathematical transformation that tells us how to warp one image to align with another. Think of it like a recipe that says "stretch this corner, rotate a bit, and shift left" to make two images line up perfectly.

For each pair of images, the app:
- Takes the matching points found by LoFTR
- Uses RANSAC (a smart algorithm that ignores bad matches)
- Calculates a homography matrix (a 3x3 grid of numbers)
- This matrix is like instructions for how to transform one image to match another

### Step 4: Choose Reference Image
The app picks one image as the "anchor" (usually the one in the middle with most connections to other images). All other images will be aligned to this reference.

### Step 5: Align All Images
Using the homography matrices, the app transforms each image so they all line up in the same coordinate system. It's like arranging puzzle pieces on a table.

### Step 6: Create Canvas
The app calculates how big the final panorama needs to be by checking where all the transformed images will fit.

### Step 7: Blend Images
Finally, all images are placed on the canvas and blended together. Where images overlap, the app smoothly combines them to avoid visible seams.

### Step 8: Done!
You get one beautiful wide panoramic image!

---

## 📸 Sample Results

### Taj Mahal Panorama

![Taj Mahal](stitched_images/Tajmahal.PNG)

A stunning panoramic view of the iconic Taj Mahal monument. Multiple overlapping photos were stitched together to capture the full grandeur of this architectural masterpiece. The algorithm successfully matched the intricate marble details, symmetrical domes, and surrounding gardens to create a seamless wide-angle view.

---

### Strawberry Field Panorama

![Strawberry Field](stitched_images/strawberry.PNG)

A wide panoramic view of a strawberry field. This demonstrates the algorithm's ability to handle natural scenes with repetitive patterns like leaves and fruits. Despite the challenging organic textures, the AI successfully identified matching features across multiple images to create a smooth, continuous panorama of the strawberry plants.

---

## 💻 Usage

### Web Interface
1. Open http://localhost:3000
2. Click "Choose Images" and select 2+ overlapping photos
3. Click "Stitch Images"
4. Wait 10-30 seconds
5. Download your panorama!

### Command Line
```bash
python main.py
```

---

## 📊 Requirements

- Python 3.7+
- Node.js 14+
- 4GB+ RAM (8GB recommended)
- Optional: NVIDIA GPU for faster processing

---

## 🎯 Tips for Best Results

- Take photos with 30-50% overlap between consecutive shots
- Keep camera level and steady
- Use consistent lighting
- Avoid moving objects in the scene
- Rotate around the camera's center point

---


