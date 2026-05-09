import google.generativeai as genai
from PIL import Image

# Configure API
genai.configure(api_key="AIzaSyBru63rbPkRikkiRUKdvoc2xwv08T-LqKA")

# List available models
for m in genai.list_models():
    if "generateContent" in m.supported_generation_methods:
        print(m.name)

# Load model
model = genai.GenerativeModel("models/gemini-2.0-flash")
# Inputs
question = input("Enter your medical question: ")
image_path = input("Enter image path: ")

# Open image
image = Image.open(image_path)

try:
    response = model.generate_content([question, image])

    print("\nDoctor Assistant Response:\n")
    print(response.text)

except Exception as e:
    print("\nError:")
    print(e)