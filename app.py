import streamlit as st
import os
import requests
from PIL import Image
import urllib.parse

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Multimodal Gemini Hub",
    page_icon="♊",
    layout="wide"
)

# ----------------- CUSTOM STYLE INJECTION -----------------
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    
    html, body, [class*="css"], .stMarkdown {
        font-family: 'Outfit', sans-serif;
    }
    
    .gemini-header {
        padding: 1.5rem;
        background: linear-gradient(135deg, #1a084e, #6c5ce7);
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(108, 92, 231, 0.25);
    }
    
    .gemini-title {
        font-weight: 800;
        font-size: 2.5rem;
        margin: 0;
    }
    
    .gemini-subtitle {
        font-weight: 300;
        font-size: 1.1rem;
        margin-top: 5px;
        opacity: 0.9;
    }
    
    .card-dark {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1.25rem;
        margin-bottom: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# ----------------- INITIALIZE SESSION STATE -----------------
if "gemini_messages" not in st.session_state:
    st.session_state.gemini_messages = []
if "api_key" not in st.session_state:
    st.session_state.api_key = ""

# Prefill greeting
if not st.session_state.gemini_messages:
    st.session_state.gemini_messages.append({
        "role": "assistant",
        "content": "Hello! I am your Multimodal Gemini Chatbot. I can chat with you, describe images, and even generate AI art. Please configure your API key in the sidebar to start, or use my built-in simulator mode."
    })

# ----------------- SIDEBAR KEY CONFIG -----------------
with st.sidebar:
    st.image("https://img.icons8.com/color/96/google-gemini.png", width=80)
    st.markdown("## Gemini Hub Settings")
    st.markdown("Configure your AI model keys and parameters.")
    
    st.divider()
    
    # Secure API Key input
    api_key_input = st.text_input("Gemini API Key:", type="password", value=st.session_state.api_key, placeholder="AIzaSy...")
    if api_key_input:
        st.session_state.api_key = api_key_input
        
    st.divider()
    
    # Connection state
    if st.session_state.api_key:
        st.success("🔑 API Key Loaded")
    else:
        st.warning("⚠️ Running in Simulator Mode")
        st.caption("Provide an API Key in the box above to link your live Google Generative AI account.")
        
    st.divider()
    st.caption("Active Model: `gemini-1.5-flash`")
    st.caption("Art Generator: `Pollinations AI Engine`")

# ----------------- GEMINI SERVICE WRAPPERS -----------------
def query_gemini_text(prompt, history):
    """Queries Gemini 1.5 text model. Falls back to simulator if no key."""
    if not st.session_state.api_key:
        # Simulator Mock responses
        time_delay = len(prompt) * 0.01
        import time
        time.sleep(min(time_delay, 1.5))
        prompt_lower = prompt.lower()
        if "hello" in prompt_lower or "hi" in prompt_lower:
            return "Hello there! I'm the Gemini chatbot simulator. How can I help you explore multimodal features today?"
        elif "gemini" in prompt_lower:
            return "Gemini is Google's next-generation family of multimodal AI models. It natively reasons across text, audio, images, video, and code."
        else:
            return f"Simulated Response: You asked '{prompt}'. In live mode, this request queries the gemini-1.5-flash endpoint and generates structured outputs. Please add your API key in the sidebar to link it!"
            
    try:
        import google.generativeai as genai
        genai.configure(api_key=st.session_state.api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # Format history for Gemini SDK
        chat = model.start_chat(history=[])
        # Simple query
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error querying Gemini API: {e}. Please ensure your API key is valid."

def query_gemini_vision(image_file, prompt):
    """Queries Gemini 1.5 Vision model with text prompt + image."""
    if not st.session_state.api_key:
        return f"Simulated Vision Output:\n\nI have successfully received your image '{image_file.name}' ({image_file.size} bytes).\n\nIn live mode, Gemini 1.5 analyzes the pixels along with your prompt ('{prompt}') and can detail the colors, shapes, text, or overall layout. Add your API key in the sidebar to try it!"
        
    try:
        import google.generativeai as genai
        genai.configure(api_key=st.session_state.api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # Load image via PIL
        img = Image.open(image_file)
        
        # Generate multimodal content
        response = model.generate_content([prompt, img])
        return response.text
    except Exception as e:
        return f"Error analyzing image with Gemini API: {e}."

# ----------------- MAIN INTERFACE -----------------
st.markdown("""
    <div class="gemini-header">
        <h1 class="gemini-title">Multimodal Gemini Chatbot</h1>
        <p class="gemini-subtitle">Text discussion, Image understanding & AI Art generation dashboard</p>
    </div>
""", unsafe_allow_html=True)

# Tabs Navigation
tab_chat, tab_vision, tab_paint = st.tabs(["💬 Text Chat", "👁️ Vision (Image Understanding)", "🎨 Paint (Image Generation)"])

# ----------------- TAB 1: TEXT CHAT -----------------
with tab_chat:
    st.markdown("### Chat Console")
    
    chat_box = st.container(height=450)
    with chat_box:
        for msg in st.session_state.gemini_messages:
            if msg["role"] == "user":
                st.chat_message("user").write(msg["content"])
            else:
                st.chat_message("assistant").write(msg["content"])
                
    if user_query := st.chat_input("Ask Gemini anything...", key="chat_tab_input"):
        # Display user message
        with chat_box:
            st.chat_message("user").write(user_query)
        st.session_state.gemini_messages.append({"role": "user", "content": user_query})
        
        # Query API
        with st.spinner("Gemini thinking..."):
            reply = query_gemini_text(user_query, st.session_state.gemini_messages)
            
        # Display and save assistant reply
        st.session_state.gemini_messages.append({"role": "assistant", "content": reply})
        with chat_box:
            st.chat_message("assistant").write(reply)
            
        st.rerun()

# ----------------- TAB 2: VISION ASSISTANT -----------------
with tab_vision:
    st.markdown("### Vision Console")
    
    col_v_input, col_v_output = st.columns([1, 1])
    
    with col_v_input:
        st.write("#### Upload Image")
        uploaded_image = st.file_uploader("Upload an image file (PNG/JPG/JPEG):", type=["png", "jpg", "jpeg"], key="vision_uploader")
        
        if uploaded_image is not None:
            # Display uploaded image preview
            st.image(uploaded_image, caption="Uploaded Image Preview", use_container_width=True)
            
        vision_prompt = st.text_input("Ask a question about this image:", value="Describe this image in detail.", key="vision_prompt_input")
        
        submit_vision = st.button("Submit to Gemini Vision", key="vision_submit_btn", use_container_width=True)
        
    with col_v_output:
        st.write("#### Gemini Analysis")
        if submit_vision:
            if uploaded_image is None:
                st.warning("Please upload an image first!")
            else:
                with st.spinner("Analyzing image pixels..."):
                    vision_result = query_gemini_vision(uploaded_image, vision_prompt)
                st.markdown(f"""
                    <div class="card-dark">
                        <p style="white-space: pre-wrap; font-size: 0.95rem; line-height: 1.4;">{vision_result}</p>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("Upload an image and ask a question on the left to view Gemini's analysis here.")

# ----------------- TAB 3: ART GENERATOR -----------------
with tab_paint:
    st.markdown("### AI Art Studio")
    
    col_p_input, col_p_output = st.columns([1, 1])
    
    with col_p_input:
        st.write("#### Inscribe Prompt")
        art_prompt = st.text_area("Describe the image you want to generate:", placeholder="An astronaut riding a horse on Mars, digital art, high resolution, cinematic lighting.", key="art_prompt_input")
        
        c_p1, c_p2 = st.columns(2)
        width = c_p1.selectbox("Width:", [512, 1024, 768], index=1)
        height = c_p2.selectbox("Height:", [512, 1024, 768], index=1)
        
        generate_art = st.button("Generate AI Image", key="art_generate_btn", use_container_width=True)
        
    with col_p_output:
        st.write("#### Generated Output")
        if generate_art:
            if not art_prompt.strip():
                st.warning("Please enter a description prompt!")
            else:
                with st.spinner("Painting canvas with AI..."):
                    # Encode prompt
                    encoded_prompt = urllib.parse.quote(art_prompt.strip())
                    art_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width={width}&height={height}&nologo=true"
                    
                    try:
                        # Fetch/Verify image exists
                        res = requests.get(art_url)
                        if res.status_code == 200:
                            st.image(art_url, caption=f"Prompt: '{art_prompt}'", use_container_width=True)
                            
                            # Download option
                            st.download_button(
                                label="Download Image",
                                data=res.content,
                                file_name="ai_art_output.jpg",
                                mime="image/jpeg",
                                use_container_width=True
                            )
                        else:
                            st.error("Failed to generate image from canvas server.")
                    except Exception as e:
                        st.error(f"Image generation request error: {e}")
        else:
            st.info("Type a prompt details on the left and click generate to view AI art outputs.")
