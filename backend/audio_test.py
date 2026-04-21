import os
import wave
from google import genai

# Initialize the client
client = genai.Client(api_key="AIzaSyB8s1KM5mV_7xHpmx2SqaXY8YbWrc2VgrA")

model_id = "gemini-2.5-flash-preview-tts"
text_prompt = "Hello sir. I am Jarvis, your personal AI assistant. All systems are fully operational."

print("🎙️ Asking Jarvis to generate audio...")

try:
    # 1. config srasori dictionary hishebe pathano hocche jate mime-type er jamela na hoy
    response = client.models.generate_content(
        model=model_id,
        contents=text_prompt,
        config={"response_modalities": ["AUDIO"]}
    )

    # 2. Raw PCM audio data ber kore ana
    audio_data = response.candidates[0].content.parts[0].inline_data.data
    
    # 3. Python er 'wave' module diye proper .wav header shoho file save kora
    output_filename = "jarvis_voice.wav"
    with wave.open(output_filename, "wb") as wf:
        wf.setnchannels(1)       # Mono audio
        wf.setsampwidth(2)       # 2 bytes = 16-bit
        wf.setframerate(24000)   # Gemini TTS default sample rate hocche 24000 Hz
        wf.writeframes(audio_data)

    print(f"✅ Audio generated successfully! Saved as: {output_filename}")
    print("🔊 You can now play the file in your media player.")

except Exception as e:
    print(f"❌ An error occurred: {e}")