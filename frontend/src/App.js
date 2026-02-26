import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [selectedFiles, setSelectedFiles] = useState([]);
  const [previews, setPreviews] = useState([]);
  const [stitchedImage, setStitchedImage] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileSelect = (e) => {
    const files = Array.from(e.target.files);
    
    if (files.length < 2) {
      setError('Please select at least 2 images');
      return;
    }

    setSelectedFiles(files);
    setError('');

    const previewUrls = files.map(file => URL.createObjectURL(file));
    setPreviews(previewUrls);
  };

  const handleStitch = async () => {
    if (selectedFiles.length < 2) {
      setError('Please select at least 2 images');
      return;
    }

    setLoading(true);
    setError('');

    const formData = new FormData();
    selectedFiles.forEach((file) => {
      formData.append('images', file);
    });

    try {
      const response = await axios.post('http://localhost:5001/stitch', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
        responseType: 'blob'
      });

      const imageUrl = URL.createObjectURL(response.data);
      setStitchedImage(imageUrl);
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to stitch images. Make sure the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setSelectedFiles([]);
    setPreviews([]);
    setStitchedImage(null);
    setError('');
  };

  return (
    <div className="App">
      <div className="container">
        <h1>Image Stitching</h1>
        <p className="subtitle">Upload multiple images to create a panorama</p>

        <div className="upload-section">
          <label htmlFor="file-input" className="file-label">
            <span>Choose Images</span>
            <input
              id="file-input"
              type="file"
              multiple
              accept="image/*"
              onChange={handleFileSelect}
              className="file-input"
            />
          </label>
          
          {selectedFiles.length > 0 && (
            <p className="file-count">{selectedFiles.length} image(s) selected</p>
          )}
        </div>

        {error && <div className="error">{error}</div>}

        {previews.length > 0 && (
          <div className="preview-section">
            <h3>Selected Images</h3>
            <div className="preview-grid">
              {previews.map((preview, index) => (
                <img key={index} src={preview} alt={`Preview ${index + 1}`} className="preview-image" />
              ))}
            </div>
          </div>
        )}

        {selectedFiles.length >= 2 && !stitchedImage && (
          <button onClick={handleStitch} disabled={loading} className="stitch-btn">
            {loading ? 'Stitching...' : 'Stitch Images'}
          </button>
        )}

        {stitchedImage && (
          <div className="result-section">
            <h3>Stitched Panorama</h3>
            <img src={stitchedImage} alt="Stitched result" className="result-image" />
            <button onClick={handleReset} className="reset-btn">Stitch New Images</button>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
