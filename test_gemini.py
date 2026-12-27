import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise RuntimeError("Set GOOGLE_API_KEY in your local environment before running this test.")

genai.configure(api_key=GOOGLE_API_KEY)
models = genai.list_models(model_name="gemini-2.5-pro")

for model in models:
    print(model.name, "→", model.supported_generation_methods)
