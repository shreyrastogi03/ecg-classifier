# Complete Step-by-Step Implementation Guide

This guide will walk you through setting up the ECG Image Classification web application from scratch.

## 📋 Prerequisites

Before starting, ensure you have:
- ✅ Python 3.8 or higher installed
- ✅ pip (Python package installer)
- ✅ Your trained `model.h5` file
- ✅ Basic command line knowledge
- ✅ A code editor (VS Code, Sublime, etc.)

---

## 🚀 Step 1: Create Project Structure

### 1.1 Create Main Folder

Open terminal/command prompt and run:

```bash
# Create main project folder
mkdir ecg-classifier
cd ecg-classifier

# Create subfolders
mkdir backend
mkdir frontend
```

Your structure should look like:
```
ecg-classifier/
├── backend/
└── frontend/
```

---

## 📁 Step 2: Set Up Backend

### 2.1 Create Backend Files

Navigate to backend folder:
```bash
cd backend
```

### 2.2 Create `app.py`

Create a new file named `app.py` and paste the backend code provided in the artifacts.

**Quick create with nano (Linux/Mac):**
```bash
nano app.py
# Paste the code, then press Ctrl+X, Y, Enter
```

**Quick create with notepad (Windows):**
```bash
notepad app.py
# Paste the code, then save and close
```

### 2.3 Create `requirements.txt`

Create a new file named `requirements.txt`:

```bash
# Using echo (works on all platforms)
echo fastapi==0.104.1 > requirements.txt
echo uvicorn==0.24.0 >> requirements.txt
echo python-multipart==0.0.6 >> requirements.txt
echo pillow==10.1.0 >> requirements.txt
echo numpy==1.24.3 >> requirements.txt
echo tensorflow==2.15.0 >> requirements.txt
echo h5py==3.10.0 >> requirements.txt
```

Or create manually with the content from the artifacts.

### 2.4 Place Your Model File

**IMPORTANT:** Copy your `model.h5` file into the `backend/` folder.

```bash
# If your model is in Downloads folder:
# Linux/Mac:
cp ~/Downloads/model.h5 .

# Windows:
copy %USERPROFILE%\Downloads\model.h5 .
```

Verify it's there:
```bash
ls -la model.h5    # Linux/Mac
dir model.h5       # Windows
```

### 2.5 Install Backend Dependencies

```bash
# Make sure you're in the backend folder
pip install -r requirements.txt
```

This will take a few minutes. You should see:
```
Successfully installed fastapi-0.104.1 uvicorn-0.24.0 ...
```

**If you encounter errors:**
- Try: `pip install --upgrade pip`
- Then retry: `pip install -r requirements.txt`

---

## 🎨 Step 3: Set Up Frontend

### 3.1 Navigate to Frontend Folder

```bash
# From backend folder
cd ../frontend
```

### 3.2 Create `streamlit_app.py`

Create the file and paste the frontend code from the artifacts:

```bash
nano streamlit_app.py  # or use notepad on Windows
```

### 3.3 Create `requirements.txt`

```bash
echo streamlit==1.28.1 > requirements.txt
echo requests==2.31.0 >> requirements.txt
echo pillow==10.1.0 >> requirements.txt
echo plotly==5.17.0 >> requirements.txt
```

Or create manually with the content from the artifacts.

### 3.4 Install Frontend Dependencies

```bash
pip install -r requirements.txt
```

---

## ✅ Step 4: Verify Installation

### 4.1 Create and Run Verification Script

Go back to the main project folder:
```bash
cd ..  # Now you're in ecg-classifier/
```

Create `check_requirements.py` using the code from artifacts.

Run the verification:
```bash
python check_requirements.py
```

You should see all green checkmarks (✅). If you see red X's (❌), fix those issues first.

---

## 🎮 Step 5: Run the Application

### Method 1: Using Two Terminals (Recommended)

#### Terminal 1 - Backend:
```bash
cd ecg-classifier/backend
python app.py
or
uvicorn app:app --reload
```

**Expected output:**
```
============================================================
Starting ECG Image Classification API Server
============================================================
Loading model from: model.h5
✓ Model loaded successfully!
✓ Using input size: (224, 224)
✓ Number of classes: 4
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**✅ Success indicators:**
- Model loaded successfully
- No error messages
- Server running on port 8000

**❌ If you see errors:**
- Check model.h5 is in backend folder
- Review TROUBLESHOOTING.md

#### Terminal 2 - Frontend:
Open a **new** terminal window/tab:

```bash
cd ecg-classifier/frontend
streamlit run streamlit_app.py
```

**Expected output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.1.x:8501
```

Your browser should automatically open to `http://localhost:8501`

**✅ Success indicators:**
- Browser opens automatically
- You see the ECG Classifier interface
- Sidebar shows "Backend server is running" ✅

---

### Method 2: Using Setup Scripts (Alternative)

#### For Linux/Mac:

1. Create `setup.sh` and `run.sh` from artifacts
2. Make executable:
   ```bash
   chmod +x setup.sh run.sh
   ```
3. Run setup once:
   ```bash
   ./setup.sh
   ```
4. Run application:
   ```bash
   ./run.sh
   ```

#### For Windows:

1. Create `setup.bat` and `run.bat` from artifacts
2. Double-click `setup.bat` (run once)
3. Double-click `run.bat` to start application

---

## 🧪 Step 6: Test the Application

### 6.1 Check Server Status

Look at the left sidebar in the Streamlit interface:
- Should show: "✅ Backend server is running"
- Should show: "✅ Model is loaded"

**If you see red X's:**
- Make sure backend is running in Terminal 1
- Check backend terminal for errors

### 6.2 Upload and Test an Image

1. **Prepare a test image:**
   - Use any ECG image (JPG or PNG)
   - Recommended size: 224x224 or larger

2. **Upload the image:**
   - Click "Browse files" in the upload section
   - Select your test ECG image

3. **Classify:**
   - Click the "🔍 Classify ECG" button
   - Wait for analysis (2-5 seconds)

4. **View results:**
   - Predicted class should appear
   - Confidence percentage displayed
   - Chart showing all class probabilities

### 6.3 Expected Results

**Good prediction:**
```
🟢 Normal Person
   Normal/Healthy ECG
   92.45%
   Confidence Level
```

**With chart showing:**
- Normal Person: 92.45%
- Abnormal: 5.23%
- HMI: 1.82%
- MI Patients: 0.50%

---

## 🔍 Step 7: Testing Backend API (Optional)

You can test the backend directly without the frontend:

### Test 1: Health Check
```bash
curl http://127.0.0.1:8000/health
```

**Expected:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "model_path": "model.h5",
  "input_size": [224, 224],
  "num_classes": 4
}
```

### Test 2: Interactive API Docs
Open in browser: `http://127.0.0.1:8000/docs`

You'll see Swagger UI where you can:
- Test the `/predict` endpoint
- Upload test images
- See response format

### Test 3: Predict with curl
```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/your/test_ecg.jpg"
```

---

## 📚 Step 8: Understanding the Interface

### Sidebar Sections:

1. **About the Application**
   - Information about the 4 ECG classes
   - Expandable descriptions

2. **Server Status**
   - Real-time backend health check
   - Model loading status
   - Server details

3. **Instructions**
   - Quick guide for using the app

4. **Disclaimer**
   - Medical usage warning

### Main Interface:

**Left Column:**
- File upload area
- Image preview
- Classify button
- Image information

**Right Column:**
- Prediction results
- Confidence level
- Visual chart
- Detailed class probabilities

---

## 🎯 Step 9: Common First-Time Issues

### Issue 1: "Backend not responding"
**Solution:**
```bash
# Check if backend is running
curl http://127.0.0.1:8000/health

# If not, start it:
cd backend
python app.py
```

### Issue 2: "Model not found"
**Solution:**
```bash
# Verify model location
ls backend/model.h5  # Should exist

# If not, copy it:
cp /path/to/your/model.h5 backend/
```

### Issue 3: "Import Error: No module named X"
**Solution:**
```bash
# Reinstall dependencies
cd backend
pip install -r requirements.txt

cd ../frontend
pip install -r requirements.txt
```

### Issue 4: Port already in use
**Solution:**
```bash
# Find process on port 8000
# Linux/Mac:
lsof -ti:8000 | xargs kill -9

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

---

## 🎓 Step 10: Customization (Optional)

### Change Class Names

Edit `backend/app.py`:
```python
CLASS_LABELS = [
    "Your Class 1 Name",
    "Your Class 2 Name",
    "Your Class 3 Name",
    "Your Class 4 Name"
]
```

Also update `frontend/streamlit_app.py` in the `CLASS_INFO` dictionary.

### Change Colors

Edit `frontend/streamlit_app.py`:
```python
CLASS_INFO = {
    "Your Class": {
        "description": "Description",
        "color": "#FF0000",  # Change this hex color
        "icon": "🔴"         # Change emoji
    }
}
```

### Change Input Size

If your model uses different input size, edit `backend/app.py`:
```python
INPUT_SIZE = (256, 256)  # Instead of (224, 224)
```

---

## 📊 Step 11: Monitoring and Logs

### View Backend Logs
The backend terminal shows:
- Model loading status
- Prediction requests
- Errors and warnings

Example log:
```
✓ Prediction made: Normal Person (92.45%)
INFO:     127.0.0.1:53842 - "POST /predict HTTP/1.1" 200 OK
```

### View Frontend Logs
The frontend terminal shows:
- Streamlit server status
- Page loads
- Widget interactions

---

## 🛑 Step 12: Stopping the Application

### Graceful Shutdown:

1. **Stop Frontend:**
   - Go to Terminal 2
   - Press `Ctrl+C`
   - Confirm with `y` if prompted

2. **Stop Backend:**
   - Go to Terminal 1
   - Press `Ctrl+C`

Both servers will shut down cleanly.

---

## 🔄 Step 13: Restarting After Shutdown

To run again later:

```bash
# Terminal 1
cd ecg-classifier/backend
python app.py

# Terminal 2 (new window)
cd ecg-classifier/frontend
streamlit run streamlit_app.py
```

---

## 📦 Step 14: Deployment Preparation (Optional)

For production deployment, consider:

### Use Virtual Environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt
```

### Use Production Server:
```bash
# Instead of: python app.py
# Use: gunicorn
pip install gunicorn
gunicorn app:app --bind 0.0.0.0:8000 --workers 4
```

### Environment Variables:
```bash
export MODEL_PATH=/path/to/model.h5
export API_HOST=0.0.0.0
export API_PORT=8000
```

---

## ✅ Final Checklist

Before considering setup complete:

- [ ] Both terminals show no errors
- [ ] Frontend loads in browser
- [ ] Sidebar shows both green checkmarks
- [ ] Can upload an image
- [ ] Classification returns results
- [ ] Confidence scores display correctly
- [ ] Chart renders properly
- [ ] Detailed predictions expandable section works

---

## 🎉 Success!

If you've completed all steps and the checklist passes, congratulations! Your ECG Image Classification application is fully operational.

### What You've Built:
- ✅ FastAPI backend with TensorFlow model serving
- ✅ Streamlit frontend with interactive UI
- ✅ Real-time image classification system
- ✅ Professional medical-themed interface

### Next Steps:
1. Test with various ECG images
2. Customize the interface to your needs
3. Consider adding more features:
   - Batch processing
   - History of predictions
   - Export results to PDF
   - User authentication
   - Database integration

---

## 📞 Getting Help

If you encounter issues:

1. **Check the logs** in both terminals
2. **Review TROUBLESHOOTING.md** for common issues
3. **Run `check_requirements.py`** to verify setup
4. **Test backend directly** at http://127.0.0.1:8000/docs

---

**Enjoy your ECG Classification Application! 🏥📊**