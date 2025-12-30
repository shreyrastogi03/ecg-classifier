from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import numpy as np
import io
import uvicorn
import os

import tensorflow as tf
from tensorflow import keras

# Initialize FastAPI app
app = FastAPI(title="Image Classification API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the model
MODEL_PATH = "model.h5"

try:
    print(f"Attempting to load model from: {MODEL_PATH}")
    model = keras.models.load_model(MODEL_PATH, compile=False)
    print("Model loaded successfully!")
    
    # Get input shape from model
    input_shape = model.input_shape[1:3]  # (height, width)
    print(f"Model input shape: {input_shape}")
except Exception as e:
    print(f"Error loading model: {e}")
    import traceback
    traceback.print_exc()
    model = None
    input_shape = (224, 224)  # Default fallback

# Define your class labels here
CLASS_LABELS = [
    "MI Patients (240x12=2880)",
    "HMI (172x12=2064)",
    "Abnormal (233x12=2796)",
    "Normal Person (284x12=3408)"
]


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Image Classification API",
        "status": "running",
        "model_loaded": model is not None
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


@app.post("/predict/")
async def predict_with_slash(file: UploadFile = File(...)):
    """Predict endpoint with trailing slash"""
    return await predict(file)


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    """
    Predict the class of an uploaded image
    """
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Validate file type (only if content_type is available)
    if file.content_type and not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    try:
        # Read image file
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        # Convert to RGB if necessary
        if image.mode != "RGB":
            image = image.convert("RGB")
        
        # Resize to model's expected input size
        image = image.resize(input_shape)
        
        # Convert to numpy array
        img_array = np.array(image)
        
        # Normalize the image (0-255 to 0-1)
        img_array = img_array.astype(np.float32) / 255.0
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        # Make prediction
        predictions = model.predict(img_array)
        
        # Get predicted class
        predicted_class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class_idx])
        
        # Get class label
        predicted_class = CLASS_LABELS[predicted_class_idx] if predicted_class_idx < len(CLASS_LABELS) else f"class_{predicted_class_idx}"
        
        # Prepare all class probabilities
        all_predictions = {
            CLASS_LABELS[i] if i < len(CLASS_LABELS) else f"class_{i}": float(predictions[0][i])
            for i in range(len(predictions[0]))
        }
        
        return {
            "success": True,
            "predicted_class": predicted_class,
            "confidence": confidence,
            "all_predictions": all_predictions
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)