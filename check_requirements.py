#!/usr/bin/env python3
"""
Requirements Checker for ECG Classifier Application
This script verifies that all dependencies are correctly installed
"""

import sys
import subprocess
from pathlib import Path

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def check_python_version():
    """Check Python version"""
    print_section("Python Version Check")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 8:
        print("✅ Python version is compatible (3.8+)")
        return True
    else:
        print("❌ Python 3.8 or higher is required")
        return False

def check_package(package_name, import_name=None):
    """Check if a package is installed and importable"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"✅ {package_name} - Installed")
        return True
    except ImportError:
        print(f"❌ {package_name} - NOT installed")
        return False

def check_backend_packages():
    """Check backend dependencies"""
    print_section("Backend Dependencies")
    
    packages = {
        "fastapi": "fastapi",
        "uvicorn": "uvicorn",
        "python-multipart": "multipart",
        "pillow": "PIL",
        "numpy": "numpy",
        "tensorflow": "tensorflow",
        "h5py": "h5py"
    }
    
    results = []
    for package, import_name in packages.items():
        results.append(check_package(package, import_name))
    
    return all(results)

def check_frontend_packages():
    """Check frontend dependencies"""
    print_section("Frontend Dependencies")
    
    packages = {
        "streamlit": "streamlit",
        "requests": "requests",
        "pillow": "PIL",
        "plotly": "plotly"
    }
    
    results = []
    for package, import_name in packages.items():
        results.append(check_package(package, import_name))
    
    return all(results)

def check_file_structure():
    """Check if required files and folders exist"""
    print_section("File Structure Check")
    
    base_dir = Path.cwd()
    
    required_structure = {
        "backend": {
            "type": "dir",
            "files": ["app.py", "requirements.txt", "model.h5"]
        },
        "frontend": {
            "type": "dir",
            "files": ["streamlit_app.py", "requirements.txt"]
        }
    }
    
    all_good = True
    
    for folder, info in required_structure.items():
        folder_path = base_dir / folder
        
        if folder_path.exists() and folder_path.is_dir():
            print(f"✅ {folder}/ directory exists")
            
            for file in info["files"]:
                file_path = folder_path / file
                if file_path.exists():
                    print(f"  ✅ {folder}/{file}")
                else:
                    print(f"  ❌ {folder}/{file} - MISSING")
                    if file == "model.h5":
                        print(f"     ⚠️  Please place your model.h5 file in the backend/ folder")
                    all_good = False
        else:
            print(f"❌ {folder}/ directory - NOT FOUND")
            all_good = False
    
    return all_good

def check_tensorflow_gpu():
    """Check if TensorFlow can detect GPUs"""
    print_section("GPU Availability (Optional)")
    
    try:
        import tensorflow as tf
        gpus = tf.config.list_physical_devices('GPU')
        
        if gpus:
            print(f"✅ {len(gpus)} GPU(s) detected:")
            for gpu in gpus:
                print(f"   - {gpu.name}")
        else:
            print("ℹ️  No GPU detected (CPU will be used)")
            print("   This is fine for inference, but predictions may be slower")
    except Exception as e:
        print(f"⚠️  Could not check GPU: {e}")

def check_ports():
    """Check if required ports are available"""
    print_section("Port Availability Check")
    
    import socket
    
    ports = {
        8000: "Backend API",
        8501: "Frontend UI"
    }
    
    for port, service in ports.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        
        if result == 0:
            print(f"⚠️  Port {port} ({service}) - IN USE")
            print(f"   You may need to stop the existing service or change the port")
        else:
            print(f"✅ Port {port} ({service}) - Available")

def test_model_loading():
    """Test if the model can be loaded"""
    print_section("Model Loading Test")
    
    model_path = Path("backend/model.h5")
    
    if not model_path.exists():
        print("❌ Cannot test model loading - model.h5 not found")
        return False
    
    try:
        import tensorflow as tf
        print(f"Loading model from: {model_path}")
        model = tf.keras.models.load_model(str(model_path), compile=False)
        print("✅ Model loaded successfully!")
        print(f"   Input shape: {model.input_shape}")
        print(f"   Output shape: {model.output_shape}")
        return True
    except Exception as e:
        print(f"❌ Model loading failed: {e}")
        return False

def print_summary(checks):
    """Print summary of all checks"""
    print_section("Summary")
    
    total = len(checks)
    passed = sum(checks.values())
    
    print(f"\nPassed: {passed}/{total} checks")
    
    if passed == total:
        print("\n🎉 All checks passed! You're ready to run the application.")
        print("\nTo start the application:")
        print("  Terminal 1: cd backend && python app.py")
        print("  Terminal 2: cd frontend && streamlit run streamlit_app.py")
    else:
        print("\n⚠️  Some checks failed. Please review the errors above.")
        print("\nCommon fixes:")
        print("  - Install missing packages: pip install -r requirements.txt")
        print("  - Place model.h5 in the backend/ folder")
        print("  - Ensure you're in the correct directory")

def main():
    """Run all checks"""
    print("""
    ╔══════════════════════════════════════════════════════╗
    ║   ECG Classifier - Requirements Checker              ║
    ║   Verifying installation and dependencies            ║
    ╚══════════════════════════════════════════════════════╝
    """)
    
    checks = {
        "Python Version": check_python_version(),
        "File Structure": check_file_structure(),
        "Backend Packages": check_backend_packages(),
        "Frontend Packages": check_frontend_packages(),
        "Model Loading": test_model_loading(),
    }
    
    # Optional checks (don't affect overall status)
    check_tensorflow_gpu()
    check_ports()
    
    print_summary(checks)
    
    # Exit with appropriate code
    sys.exit(0 if all(checks.values()) else 1)

if __name__ == "__main__":
    main()