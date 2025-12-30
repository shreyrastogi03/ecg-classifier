import streamlit as st
import requests
from PIL import Image
import io
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="ECG Image Classifier",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .prediction-box {
        padding: 2rem;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    .metric-card {
        padding: 1rem;
        border-radius: 8px;
        background-color: white;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
        padding: 0.75rem;
        font-size: 1.1rem;
    }
    .stButton>button:hover {
        background-color: #145a8c;
    }
    </style>
""", unsafe_allow_html=True)

# API Configuration
API_URL = "http://127.0.0.1:8000/predict"
HEALTH_URL = "http://127.0.0.1:8000/health"

# Class information
CLASS_INFO = {
    "MI Patients (240x12=2880)": {
        "description": "Myocardial Infarction (Heart Attack)",
        "details": "Acute condition where blood flow to the heart is blocked, causing heart muscle damage.",
        "color": "#FF4B4B",
        "icon": "🔴"
    },
    "HMI (172x12=2064)": {
        "description": "History of Myocardial Infarction",
        "details": "Patient has previously experienced a heart attack and shows residual ECG changes.",
        "color": "#FFA500",
        "icon": "🟠"
    },
    "Abnormal (233x12=2796)": {
        "description": "Abnormal ECG Pattern",
        "details": "ECG shows abnormalities that don't fit into other specific categories.",
        "color": "#FFD700",
        "icon": "🟡"
    },
    "Normal Person (284x12=3408)": {
        "description": "Normal/Healthy ECG",
        "details": "ECG shows normal cardiac electrical activity with no significant abnormalities.",
        "color": "#00C851",
        "icon": "🟢"
    }
}


def check_server_health():
    """Check if the backend server is running"""
    try:
        response = requests.get(HEALTH_URL, timeout=2)
        if response.status_code == 200:
            data = response.json()
            return data.get("model_loaded", False), data
        return False, None
    except:
        return False, None


def predict_image(image_file):
    """Send image to API for prediction"""
    try:
        files = {"file": image_file}
        response = requests.post(API_URL, files=files, timeout=30)
        
        if response.status_code == 200:
            return response.json(), None
        else:
            return None, f"Error: {response.status_code} - {response.text}"
    except requests.exceptions.ConnectionError:
        return None, "❌ Cannot connect to the server. Make sure the backend is running on http://127.0.0.1:8000"
    except requests.exceptions.Timeout:
        return None, "❌ Request timed out. The server might be busy."
    except Exception as e:
        return None, f"❌ Error: {str(e)}"


def create_prediction_chart(predictions):
    """Create a bar chart for predictions"""
    classes = list(predictions.keys())
    values = [predictions[c] * 100 for c in classes]
    colors = [CLASS_INFO[c]["color"] for c in classes]
    
    fig = go.Figure(data=[
        go.Bar(
            x=values,
            y=classes,
            orientation='h',
            marker=dict(color=colors),
            text=[f"{v:.2f}%" for v in values],
            textposition='auto',
            hovertemplate='<b>%{y}</b><br>Confidence: %{x:.2f}%<extra></extra>'
        )
    ])
    
    fig.update_layout(
        title="Prediction Confidence for All Classes",
        xaxis_title="Confidence (%)",
        yaxis_title="Class",
        xaxis=dict(range=[0, 100]),
        height=400,
        showlegend=False,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(size=12),
        margin=dict(l=20, r=20, t=60, b=20)
    )
    
    return fig


# Main UI
st.markdown('<p class="main-header">🏥 ECG Image Classification</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Upload an ECG image to classify cardiac conditions using AI</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("ℹ️ About the Application")
    st.write("""
    This application uses deep learning to classify ECG images into four categories:
    """)
    
    for class_name, info in CLASS_INFO.items():
        with st.expander(f"{info['icon']} {class_name.split('(')[0].strip()}"):
            st.write(f"**{info['description']}**")
            st.write(info['details'])
    
    st.divider()
    
    # Server status
    st.header("🔌 Server Status")
    is_healthy, health_data = check_server_health()
    
    if is_healthy:
        st.success("✅ Backend server is running")
        st.success("✅ Model is loaded")
        
        if health_data:
            with st.expander("📊 Server Details"):
                st.json(health_data)
    else:
        st.error("❌ Backend server is not responding")
        st.warning("**To start the server:**")
        st.code("cd backend\npython app.py", language="bash")
        st.write("or")
        st.code("cd backend\nuvicorn app:app --reload", language="bash")
    
    st.divider()
    
    st.header("📖 Instructions")
    st.markdown("""
    1. Ensure the backend server is running
    2. Upload a clear ECG image (JPG or PNG)
    3. Click "Classify ECG" button
    4. View the prediction results
    """)
    
    st.divider()
    
    st.header("⚠️ Disclaimer")
    st.warning("""
    This tool is for **educational and research purposes only**. 
    Always consult qualified healthcare professionals for medical diagnosis and treatment.
    """)

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.header("📤 Upload ECG Image")
    
    uploaded_file = st.file_uploader(
        "Choose an ECG image...",
        type=["jpg", "jpeg", "png"],
        help="Upload a clear ECG image for classification",
        key="file_uploader"
    )
    
    if uploaded_file is not None:
        # Display the uploaded image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded ECG Image", use_column_width=True)
        
        # Show image info
        with st.expander("🔍 Image Information"):
            st.write(f"**Filename:** {uploaded_file.name}")
            st.write(f"**Size:** {image.size[0]} x {image.size[1]} pixels")
            st.write(f"**Mode:** {image.mode}")
            st.write(f"**Format:** {image.format if image.format else 'Unknown'}")
        
        st.divider()
        
        # Predict button
        if st.button("🔍 Classify ECG", type="primary", use_container_width=True):
            # Check server health first
            is_healthy, _ = check_server_health()
            
            if not is_healthy:
                st.error("❌ Cannot classify: Backend server is not running!")
                st.info("Please start the backend server first.")
            else:
                with st.spinner("🔄 Analyzing ECG image..."):
                    # Reset file pointer
                    uploaded_file.seek(0)
                    
                    # Get prediction
                    result, error = predict_image(uploaded_file)
                    
                    if error:
                        st.error(error)
                    else:
                        # Store result in session state
                        st.session_state['prediction_result'] = result
                        st.success("✅ Classification complete!")
                        # st.balloons()
    else:
        st.info("👆 Please upload an ECG image to begin")

with col2:
    st.header("📊 Prediction Results")
    
    if 'prediction_result' in st.session_state:
        result = st.session_state['prediction_result']
        
        if result['success']:
            predicted_class = result['predicted_class']
            confidence = result['confidence'] * 100
            all_predictions = result['all_predictions']
            
            # Get class info
            class_info = CLASS_INFO.get(predicted_class, {
                "description": "Unknown Class",
                "details": "No description available",
                "color": "#999999",
                "icon": "⚪"
            })
            
            # Display main prediction
            st.markdown(f"""
            <div class="prediction-box">
                <h2 style="color: {class_info['color']}; margin: 0;">
                    {class_info['icon']} {predicted_class.split('(')[0].strip()}
                </h2>
                <p style="font-size: 1.1rem; margin-top: 0.5rem; color: #444;">
                    {class_info['description']}
                </p>
                <h1 style="color: {class_info['color']}; margin: 1rem 0 0.5rem 0; font-size: 3rem;">
                    {confidence:.2f}%
                </h1>
                <p style="color: #666; margin: 0; font-size: 1.1rem;">Confidence Level</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Confidence interpretation
            if confidence >= 90:
                st.success("🎯 Very High Confidence - The model is very confident in this prediction.")
            elif confidence >= 75:
                st.info("✅ High Confidence - The model is fairly confident in this prediction.")
            elif confidence >= 60:
                st.warning("⚠️ Moderate Confidence - Consider reviewing the image quality or consulting additional resources.")
            else:
                st.error("❗ Low Confidence - The model is uncertain. Please verify with medical professionals.")
            
            st.divider()
            
            # Display chart
            st.plotly_chart(create_prediction_chart(all_predictions), use_container_width=True)
            
            # Display all predictions in expandable section
            with st.expander("📋 View Detailed Predictions for All Classes"):
                sorted_predictions = sorted(all_predictions.items(), key=lambda x: x[1], reverse=True)
                
                for idx, (class_name, prob) in enumerate(sorted_predictions):
                    info = CLASS_INFO.get(class_name, {
                        "description": "Unknown",
                        "color": "#999999",
                        "icon": "⚪"
                    })
                    percentage = prob * 100
                    
                    st.markdown(f"""
                    <div class="metric-card">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <div>
                                <strong>{info['icon']} {class_name.split('(')[0].strip()}</strong><br>
                                <small style="color: #666;">{info['description']}</small>
                            </div>
                            <div style="text-align: right;">
                                <span style="color: {info['color']}; font-size: 1.5rem; font-weight: bold;">
                                    {percentage:.2f}%
                                </span>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Image info
            if 'image_info' in result:
                with st.expander("📸 Processed Image Information"):
                    img_info = result['image_info']
                    st.write(f"**Original Filename:** {img_info.get('filename', 'N/A')}")
                    st.write(f"**Original Size:** {img_info.get('original_size', 'N/A')}")
                    st.write(f"**Processed Size:** {img_info.get('processed_size', 'N/A')}")
        else:
            st.error("❌ Prediction failed. Please try again with a different image.")
    else:
        st.info("👈 Upload an ECG image and click 'Classify ECG' to see results here")
        
        # Show example information
        st.markdown("### What to expect:")
        st.write("""
        - **Predicted Class**: The most likely cardiac condition
        - **Confidence Level**: How certain the model is
        - **Detailed Probabilities**: Breakdown for all classes
        - **Visual Chart**: Easy-to-read visualization
        """)

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p><strong>⚠️ Medical Disclaimer:</strong> This tool is for educational and research purposes only. 
    Always consult with qualified healthcare professionals for medical diagnosis and treatment.</p>
    <p style="margin-top: 0.5rem; font-size: 0.9rem;">
        Made with ❤️ using Streamlit and TensorFlow
    </p>
</div>
""", unsafe_allow_html=True)