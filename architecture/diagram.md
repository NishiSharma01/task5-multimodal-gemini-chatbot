# System Architecture - Multimodal Gemini Chatbot

This document details the system design, processing pipelines, and data flow of the Multimodal Gemini Chatbot.

## Design Flow Diagram

The following Mermaid diagram maps the request/response lifecycle:

```mermaid
graph TD
    User([User Input]) --> Router{Select Streamlit Tab}
    
    subgraph Tab 1: Text Chat
        Router -- Text Chat --> TextPipe[Query Text Engine]
        TextPipe --> Key1{API Key Present?}
        Key1 -- Yes --> GeminiText[Gemini 1.5 Flash Text API]
        Key1 -- No --> SimText[Generative Simulator Fallback]
        GeminiText --> RenderText[Display Text & Update Chat History]
        SimText --> RenderText
    end
    
    subgraph Tab 2: Vision Analysis
        Router -- Image + Prompt --> ImagePipe[PIL Parse Image]
        ImagePipe --> Key2{API Key Present?}
        Key2 -- Yes --> GeminiVision[Gemini 1.5 Flash Multimodal Vision API]
        Key2 -- No --> SimVision[Vision Simulator Description]
        GeminiVision --> RenderVision[Display Image Analysis Panel]
        SimVision --> RenderVision
    end
    
    subgraph Tab 3: AI Art Generator
        Router -- Art Prompt --> ArtPipe[urllib URL Encoding]
        ArtPipe --> Pollinations[Pollinations AI Image API]
        Pollinations --> RenderArt[Display Rendered AI Art Canvas]
    end
    
    RenderText --> Dashboard[Streamlit Front-End UI]
    RenderVision --> Dashboard
    RenderArt --> Dashboard
```

## System Components

1. **Streamlit UI Hub**:
   - Organizes three modular workspaces (Chat, Vision, Art Studio) in a glassmorphic violet-themed tab interface.
   - Sidebar includes secure session-cached API key managers to authenticate requests dynamically.

2. **Gemini Multimodal Integrator**:
   - Integrates Google Generative AI SDK using the `gemini-1.5-flash` model.
   - Provides safe fallbacks for both text and vision queries if keys are absent, ensuring offline/local test sandbox evaluation works flawlessly.

3. **AI Canvas Drawer**:
   - Utilizes Pollinations AI image synthesis endpoints to render custom user art descriptions on demand.
   - Enables direct `.jpg` file download packages.
