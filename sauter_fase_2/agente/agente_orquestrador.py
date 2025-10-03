# csv_uploader_n8n/agente/orquestrador.py
from .tools import enviar_csv_para_n8n

def run_pipeline(csv_content: str):
    print(" Enviando CSV bruto para o N8N...")

    resposta_n8n = enviar_csv_para_n8n(csv_content)

    if "error" in resposta_n8n:
        print(f" Erro na comunicação com N8N: {resposta_n8n['error']}")
        return

    print("✅ Resposta recebida do N8N com sucesso!")
    return resposta_n8n
