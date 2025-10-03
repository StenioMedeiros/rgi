# csv_uploader_n8n/agente/tools.py
import requests
import os

N8N_URL = 'https://sauteruniversity.app.n8n.cloud/webhook-test/conexaoadkn8n'
TIMEOUT = 120

def enviar_csv_para_n8n(csv_content: str, filename: str = "arquivo.csv") -> dict:
    """
    Envia o CSV bruto para o N8N como arquivo.
    """
    if N8N_URL == "URL_N8N_NAO_CONFIGURADA":
        return {"error": "Configuração pendente: N8N_WEBHOOK_URL não definida em .env"}
    
    try:
        # garante UTF-8 sempre
        files = {"file": (filename, csv_content.encode("utf-8"), "text/csv")}
        response = requests.post(N8N_URL, files=files, timeout=TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f" Erro ao enviar CSV para N8N: {e}")
        return {"error": f"Erro ao enviar CSV para N8N: {str(e)}"}
    except Exception as e:
        print(f" Erro inesperado: {str(e)}")
        return {"error": f"Erro inesperado: {e}"}
