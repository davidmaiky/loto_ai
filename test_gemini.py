"""
Script para testar a configuração da API do Gemini
"""
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Verificar se a chave existe
api_key = os.getenv('GEMINI_API_KEY')
print(f"API Key encontrada: {api_key is not None}")
print(f"API Key (primeiros 10 chars): {api_key[:10] if api_key else 'NENHUMA'}")
print(f"API Key (últimos 10 chars): {api_key[-10:] if api_key else 'NENHUMA'}")
print(f"Tamanho da API Key: {len(api_key) if api_key else 0}")

# Tentar importar e configurar o Gemini
try:
    import google.generativeai as genai
    print("\n✅ Biblioteca google-generativeai importada com sucesso")
    
    if api_key:
        print("\n🔧 Tentando configurar o Gemini...")
        genai.configure(api_key=api_key)
        
        print("🔧 Tentando criar o modelo...")
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        print("✅ Modelo Gemini criado com sucesso!")
        print(f"✅ Modelo configurado: {model is not None}")
        
        # Tentar fazer uma requisição de teste
        print("\n🧪 Testando geração de conteúdo...")
        response = model.generate_content("Responda apenas com 'OK' se você conseguir me ler.")
        print(f"✅ Resposta recebida: {response.text}")
        
    else:
        print("❌ GEMINI_API_KEY não encontrada no arquivo .env")
        
except ImportError as e:
    print(f"\n❌ Erro ao importar google-generativeai: {e}")
    print("Execute: pip install google-generativeai")
    
except Exception as e:
    print(f"\n❌ Erro ao configurar Gemini: {e}")
    print(f"Tipo do erro: {type(e).__name__}")
