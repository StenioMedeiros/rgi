# csv_uploader_n8n/agente/orquestrador.py
import json
from .tools import csv_to_json_string, enviar_para_n8n
from ..analise.chat_session import start_chat_session

def run_pipeline(csv_content: str):
    print("1️⃣ Iniciando conversão de CSV para JSON...")
    
    # 1. Converte CSV para string JSON
    json_para_n8n = csv_to_json_string(csv_content)

    # Checa erros na conversão
    if '{"error' in json_para_n8n:
        erro_conversao = json.loads(json_para_n8n)
        print(f"❌ Erro de Conversão/Configuração: {erro_conversao['error']}")
        return
    
    print("✅ Conversão concluída. 2️⃣ Enviando para N8N...")
    
    # 2. Envio para N8N
    resposta_n8n = enviar_para_n8n(json_para_n8n)
    
    if "error" in resposta_n8n:
        print(f"❌ Erro na Comunicação/N8N: {resposta_n8n['error']}")
        return

    # O AGENTE PODE LER A RESPOSTA DO N8N AQUI
    print("✅ Dados processados e tabela de resposta recebida com sucesso do N8N.")
    
    # 3. Início da Análise Interativa
    # A resposta do N8N (que é a tabela final processada) é serializada para a sessão de chat
    json_para_analise = json.dumps(resposta_n8n, ensure_ascii=False, indent=2)

    print("\n\n💬 Iniciando sessão de análise interativa com a tabela retornada pelo N8N...")
    start_chat_session(json_para_analise)