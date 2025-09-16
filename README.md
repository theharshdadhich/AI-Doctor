# AI Doctor with Vision and Voice

An AI-powered medical analysis application that combines computer vision and speech recognition to provide medical insights. This app allows users to record symptoms via microphone and upload medical images to receive AI-generated medical analysis.

## Features

- 🎤 **Voice Recording**: Record symptoms directly through your microphone
- 🖼️ **Image Analysis**: Upload medical images for AI-powered analysis
- 🤖 **AI Doctor**: Get medical insights using Groq's LLM models
- 🔊 **Voice Response**: Hear the doctor's analysis in natural speech
- 🎨 **Simple Interface**: Clean Gradio interface

## Prerequisites

- Python 3.8+
- Groq API key
- ElevenLabs API key (for voice synthesis)

## Installation

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install PortAudio** (required for audio processing):
   ```bash
   # On macOS:
   brew install portaudio
   
   # On Ubuntu/Debian:
   sudo apt-get install portaudio19-dev
   ```

## Configuration

1. **Create a `.env` file** in the project root:
   ```bash
   GROQ_API_KEY=your_groq_api_key_here
   ELEVEN_API_KEY=your_elevenlabs_api_key_here
   ```

2. **Get your API keys**:
   - **Groq API Key**: Sign up at [groq.com](https://groq.com)
   - **ElevenLabs API Key**: Sign up at [elevenlabs.io](https://elevenlabs.io)

## Running the App

```bash
python gradio_app.py
```

The app will open in your browser at `http://127.0.0.1:7860`

## How to Use

1. **Record Audio**: Click the microphone button and describe your symptoms
2. **Upload Image**: Upload a medical image (X-ray, skin condition, etc.)
3. **Analyze**: The app will automatically process both inputs
4. **Review**: View the transcribed speech, doctor's analysis, and listen to the voice response



## Important Notes

⚠️ **Medical Disclaimer**: This application is for educational purposes only. Always consult with qualified healthcare professionals for medical advice and diagnosis.

## Troubleshooting

### PortAudio Issues
If you encounter PortAudio errors:
- Ensure PortAudio is properly installed
- On macOS, try: `brew install portaudio`

### API Key Issues
- Verify your API keys are correctly set in the `.env` file
- Ensure you have sufficient credits in your Groq and ElevenLabs accounts

### Audio Issues
- Ensure your microphone permissions are enabled in your browser
- Allow microphone access when prompted
