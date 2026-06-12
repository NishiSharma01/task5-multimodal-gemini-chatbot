# Multimodal Gemini Chatbot Hub ♊🎨

An interactive AI playground built using **Streamlit**, **google-generativeai**, and the **Pollinations AI** image generator. The application features a secure key management interface and exposes three dedicated tabs for **Text Consultation**, **Multimodal Image Q&A (Vision)**, and **AI Art Generation**.

---

## 🌟 Key Features

1. **Flexible Text Discussion**: Natively leverages the `gemini-1.5-flash` model for conversational QA with full session history logging.
2. **Multimodal Image Understanding**: Upload a picture (PNG/JPG/JPEG) and query Gemini about its visual details, text content, or overall layout.
3. **AI Canvas Painting**: Generate high-resolution digital art instantly from text descriptions using the Pollinations AI generator (free and requires no API keys!).
4. **API Key Security**: Input your Google AI Studio API key securely in the sidebar. The key is cached in st.session_state and never written to disk.
5. **Generative Simulator Fallback**: Enables the entire interface to function in "Simulator Mode" if an API key is not supplied, allowing developers to explore visual features immediately.

---

## 📁 Project Structure

```
task5-multimodal-gemini-chatbot/
├── app.py                      # Streamlit frontend & model query wrappers
├── requirements.txt            # Python dependencies
├── README.md                   # System Setup & Usage guide
├── .gitignore                  # Git Ignore configuration
├── architecture/
│   └── diagram.md              # System design flowchart
└── screenshots/                # Interaction screenshots
    └── placeholder.txt
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Git

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/NishiSharma01/task5-multimodal-gemini-chatbot.git
   cd task5-multimodal-gemini-chatbot
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Running the Chatbot

Start the Streamlit development server:
```bash
streamlit run app.py
```
Open [http://localhost:8501](http://localhost:8501) in your browser.

- Get a free Gemini API Key from [Google AI Studio](https://aistudio.google.com/).
- Paste it into the sidebar input box to activate live API connections.
