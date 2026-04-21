import os
from google import genai

# Initialize the client. 
# Replace with your actual API key, though setting it as an environment variable 
# via os.environ.get("GEMINI_API_KEY") is generally better practice!
client = genai.Client(api_key="AIzaSyB8s1KM5mV_7xHpmx2SqaXY8YbWrc2VgrA")

print("🔍 Finding available models for your API key...\n")

# The new syntax for fetching and listing models
for model in client.models.list():
    print(f"✅ Supported Model Name: {model.name}")