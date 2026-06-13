"""
Script para listar modelos disponíveis do Gemini
"""
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GEMINI_API_KEY')

if not api_key:
    print("❌ GEMINI_API_KEY não encontrada")
    exit(1)

try:
    import google.generativeai as genai
    
    genai.configure(api_key=api_key)
    
    print("Modelos disponíveis:")
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"  - {model.name}")
            
except Exception as e:
    print(f"❌ Erro: {e}")
