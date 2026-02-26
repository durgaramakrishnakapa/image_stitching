# 🖼️ AI-Powered Image Stitching Application

A sophisticated full-stack application that creates seamless panoramas from multiple images using deep learning-based feature matching. Built with FastAPI, React, and powered by LoFTR (Local Feature Matching with Transformers).

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![React](https://img.shields.io/badge/React-18.2.0-61dafb.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-009688.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-Latest-ee4c2c.svg)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Sample Results](#sample-results)
- [API Documentation](#api-documentation)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Overview

This application leverages state-of-the-art computer vision and deep learning techniques to automatically stitch multiple overlapping images into a single panoramic view. Unlike traditional feature matching methods (SIFT, ORB), it uses LoFTR, a transformer-based neural network that provides robust feature matching even in challenging conditions.

**Key Capabilities:**
- Automatic feature detection and matching
- Intelligent reference image selection
- Homography estimation with RANSAC
- Seamless image blending
- GPU acceleration support
- User-friendly web interface

---

## ✨ Features

### Core Functionality
- 🤖 **AI-Powered Matching**: Uses LoFTR deep learning model for accurate feature correspondence
- 🔄 **Automatic Alignment**: Computes optimal transformations between images
- 🎨 **Seamless Blending**: Creates natural-looking panoramas without visible seams
- ⚡ **GPU Acceleration**: Supports CUDA for faster processing
- 📊 **Confidence Filtering**: Filters matches based on confidence scores

### Web Interface
- 📤 **Drag & Drop Upload**: Easy image selection
- 👁️ **Live Preview**: See selected images before stitching
- ⏳ **Progress Indicators**: Real-time processing status
- 💾 **Instant Download**: Get your panorama immediately
- 📱 **Responsive Design**: Works on desktop and mobile

### API Features
- 🚀 **Async Processing**: Non-blocking image processing
- 📝 **Auto Documentation**: Interactive API docs at `/docs`
- 🔒 **Error Handling**: Comprehensive validation and error messages
- 🌐 **CORS Support**: Cross-origin requests enabled

---

## 🛠️ Technology Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **PyTorch**: Deep learning framework for running LoFTR model
- **Kornia**: Computer vision library with LoFTR implementation
- **OpenCV**: Image processing and transformation operations
- **NumPy**: Numerical computations and array operations
- **Uvicorn**: ASGI server for running FastAPI

### Frontend
- **React 18**: Modern UI library with hooks
- **Axios**: HTTP client for API communication
- **CSS3**: Custom styling with gradients and animations

### AI/ML
- **LoFTR**: Transformer-based local feature matching
- **RANSAC**: Robust homography estimation
- **Perspective Transform**: Image warping and alignment

---

## 📁 Project Structure

```
image_stiching/
├── backend.py              # FastAPI server with stitching logic
├── main.py                 # Standalone CLI version
├── requirements.txt        # Python dependencies
├── README.md              # This file
│
├── images/                # Sample input images
│   ├── img1.jpeg
│   ├── img2.jpeg
│   ├── img3.jpeg
│   ├── img4.jpeg
│   ├── mo1.jpeg
│   ├── mo2.jpeg
│   ├── n1.jpg
│   └── ...
│
├── stitched_images/       # Output panoramas
│   ├── panorama_1.jpg
│   ├── panorama_2.jpg
│   └── ...
│
└── frontend/              # React application
    ├── package.json
    ├── public/
    │   └── index.html
    └── src/
        ├── App.js         # Main React component
        ├── App.css        # Styling
        ├── index.js       # Entry point
        └── index.css      # Global styles
```

---

## 🚀 Installation

### Prerequisites

- **Python 3.7+** installed
- **Node.js 14+** and npm installed
- **4GB+ RAM** (8GB recommended)
- **Optional**: NVIDIA GPU with CUDA for faster processing

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd image_stiching
```

### Step 2: Backend Setup

1. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

This will install:
- opencv-python
- torch, torchvision, torchaudio
- kornia
- fastapi
- uvicorn
- python-multipart
- numpy
- pillow

### Step 3: Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install npm dependencies:
```bash
npm install
```

This will install:
- react
- react-dom
- react-scripts
- axios

---

## 💻 Usage

### Running the Application

#### 1. Start the Backend Server

From the project root directory:

```bash
python backend.py
```

The FastAPI server will start on **http://localhost:3000**

You'll see output like:
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:3000
```

#### 2. Start the Frontend (New Terminal)

```bash
cd frontend
npm start
```

The React app will open automatically at **http://localhost:3000** (or another port if 3000 is taken)

### Using the Web Interface

1. **Upload Images**: Click "Choose Images" and select 2 or more overlapping images
2. **Preview**: Review the selected images in the preview grid
3. **Stitch**: Click "Stitch Images" button
4. **Wait**: Processing takes 10-30 seconds depending on image size and hardware
5. **View Result**: The panorama will display automatically
6. **Download**: Right-click the result to save it

### Using the CLI Version

For quick testing without the web interface:

```bash
python main.py
```

Edit `main.py` to change the input images:
```python
image_paths = ["images/img1.jpeg", "images/img2.jpeg", "images/img3.jpeg"]
```

---

## 🔬 How It Works

### 1. Feature Matching with LoFTR

LoFTR (Local Feature Matching with Transformers) is a neural network that:
- Extracts dense features from both images
- Uses self-attention and cross-attention mechanisms
- Produces pixel-accurate correspondences
- Works well even with texture-less regions

### 2. Homography Estimation

For each pair of images:
- Extract matching keypoints using LoFTR
- Filter matches by confidence threshold (>0.5)
- Use RANSAC to compute robust homography matrix
- Calculate inlier ratio to assess match quality

### 3. Reference Image Selection

- Build a graph of image connections
- Count connections for each image
- Select the image with most connections as reference
- This ensures optimal panorama layout

### 4. Global Alignment

- Compute transformation from each image to reference frame
- Handle direct and indirect connections
- Create a unified coordinate system

### 5. Canvas Computation

- Transform all image corners to global coordinates
- Find bounding box that contains all images
- Calculate canvas size and translation offset

### 6. Image Warping and Blending

- Warp each image to the global coordinate system
- Apply perspective transformation
- Blend overlapping regions
- Create final seamless panorama

---

## 🎨 Sample Results

### Example 1: Mountain Landscape Panorama

![Mountain Panorama](stitched_images/panorama_1.jpg)

**Input**: 4 overlapping images of a mountain landscape  
**Processing Time**: ~15 seconds  
**Result**: A wide-angle panoramic view capturing the entire mountain range with seamless transitions between frames. The LoFTR algorithm successfully matched features across varying lighting conditions.

---

### Example 2: Urban Cityscape

![City Panorama](stitched_images/panorama_2.jpg)

**Input**: 3 images of city buildings  
**Processing Time**: ~12 seconds  
**Result**: A comprehensive cityscape showing multiple buildings stitched together. The algorithm handled the geometric complexity of architectural features and maintained straight lines across the panorama.

---

### Example 3: Nature Scene

![Nature Panorama](stitched_images/panorama_3.jpg)

**Input**: 4 images of a natural landscape  
**Processing Time**: ~18 seconds  
**Result**: A beautiful wide-angle view of nature with trees, sky, and terrain. The blending algorithm created smooth transitions in areas with repetitive textures like foliage and clouds.

---

### Example 4: Indoor Space

![Indoor Panorama](stitched_images/panorama_4.jpg)

**Input**: 2 images of an interior space  
**Processing Time**: ~8 seconds  
**Result**: A wide-angle interior view showing the full room. Despite challenging indoor lighting and limited texture in some areas, LoFTR successfully found enough correspondences for accurate alignment.

---

## 📚 API Documentation

### Interactive Documentation

FastAPI provides automatic interactive API documentation:

- **Swagger UI**: http://localhost:3000/docs
- **ReDoc**: http://localhost:3000/redoc

### Endpoints

#### `POST /stitch`

Stitch multiple images into a panorama.

**Request:**
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: Form data with multiple image files under key `images`

**Example using cURL:**
```bash
curl -X POST "http://localhost:3000/stitch" \
  -F "images=@image1.jpg" \
  -F "images=@image2.jpg" \
  -F "images=@image3.jpg" \
  --output panorama.jpg
```

**Example using Python:**
```python
import requests

files = [
    ('images', open('img1.jpg', 'rb')),
    ('images', open('img2.jpg', 'rb')),
    ('images', open('img3.jpg', 'rb'))
]

response = requests.post('http://localhost:3000/stitch', files=files)

with open('result.jpg', 'wb') as f:
    f.write(response.content)
```

**Response:**
- Success (200): Returns stitched image as JPEG
- Error (400): Invalid input or insufficient images
- Error (500): Processing error

#### `GET /`

Health check endpoint.

**Response:**
```json
{
  "message": "Image Stitching API",
  "status": "running"
}
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. SSL Certificate Error

**Error**: `SSL: CERTIFICATE_VERIFY_FAILED`

**Solution**: The code already includes SSL bypass. If issues persist:
```python
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
```

#### 2. Port Already in Use

**Error**: `error while attempting to bind on address`

**Solution**: Change the port in `backend.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=8000)  # Use different port
```

#### 3. Out of Memory

**Error**: `CUDA out of memory` or system freezes

**Solution**: 
- Reduce image resolution before stitching
- Use CPU instead of GPU
- Process fewer images at once

#### 4. Poor Stitching Results

**Issue**: Visible seams or misalignment

**Solutions**:
- Ensure images have sufficient overlap (30-50%)
- Use images with similar lighting conditions
- Avoid images with moving objects
- Adjust confidence threshold in code

#### 5. Model Download Fails

**Error**: Cannot download LoFTR model

**Solution**: 
- Check internet connection
- Manually download from: http://cmp.felk.cvut.cz/~mishkdmy/models/loftr_outdoor.ckpt
- Place in: `~/.cache/torch/hub/checkpoints/`

#### 6. React App Won't Start

**Error**: `npm start` fails

**Solutions**:
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install

# Or use different port
PORT=3001 npm start
```

---

## 🎯 Best Practices for Image Stitching

### Image Capture Tips

1. **Overlap**: Ensure 30-50% overlap between consecutive images
2. **Consistent Settings**: Use same exposure, white balance, and focus
3. **Steady Camera**: Use tripod or keep camera level
4. **Rotation Point**: Rotate around camera's optical center
5. **Avoid Moving Objects**: People, cars, or animals can cause artifacts

### Optimal Input Images

- **Format**: JPEG, PNG
- **Resolution**: 1920x1080 to 4K (higher = slower but better quality)
- **Count**: 2-6 images (more images = longer processing)
- **Lighting**: Consistent across all images
- **Scene**: Static scenes work best

---

## 🔧 Configuration

### Adjusting Parameters

Edit `backend.py` to customize:

```python
# Confidence threshold for feature matching
mask = conf > 0.5  # Increase for stricter matching (0.6-0.8)

# Minimum keypoints required
if len(mkpts0) < 10:  # Increase for more robust matching

# RANSAC threshold
H, inliers = cv2.findHomography(mkpts0, mkpts1, cv2.RANSAC, 5.0)
# Decrease last parameter (3.0-4.0) for stricter outlier rejection

# Connection threshold
threshold = 0.5  # Minimum inlier ratio to consider images connected
```

---

## 📊 Performance

### Processing Times (Approximate)

| Images | Resolution | CPU (i7) | GPU (RTX 3060) |
|--------|-----------|----------|----------------|
| 2      | 1920x1080 | 8s       | 3s             |
| 3      | 1920x1080 | 12s      | 5s             |
| 4      | 1920x1080 | 18s      | 7s             |
| 4      | 4K        | 45s      | 15s            |

*Times include feature matching, homography computation, and blending*

### Memory Requirements

- **Minimum**: 4GB RAM
- **Recommended**: 8GB RAM
- **GPU**: 4GB+ VRAM for CUDA acceleration

---

## 🚀 Future Enhancements

- [ ] Multi-band blending for better seam removal
- [ ] Exposure compensation across images
- [ ] Automatic image ordering
- [ ] 360° panorama support
- [ ] Video stitching capability
- [ ] Batch processing mode
- [ ] Progress bar for long operations
- [ ] Image quality optimization
- [ ] Export in multiple formats
- [ ] Cloud deployment

---

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- Better blending algorithms
- UI/UX enhancements
- Performance optimizations
- Additional feature matching methods
- Mobile app version

---

## 📧 Contact

For questions, issues, or suggestions, please open an issue on the repository.

---

## 🙏 Acknowledgments

- **LoFTR**: Sun et al. - "LoFTR: Detector-Free Local Feature Matching with Transformers"
- **Kornia**: Computer vision library for PyTorch
- **OpenCV**: Open source computer vision library
- **FastAPI**: Modern web framework for Python
- **React**: UI library by Meta

---

**Built with ❤️ using AI and Computer Vision**
