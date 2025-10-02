# csv_uploader_n8n/agente/tools.py
import json
import requests
import os
import pandas as pd
from io import StringIO

# Pega o URL do N8N da variável de ambiente
N8N_URL = os.getenv("N8N_WEBHOOK_URL", "URL_N8N_NAO_CONFIGURADA")
TIMEOUT = 120

def csv_to_json_string(csv_data: str) -> str:
    """
    Converte CSV (string) para uma string JSON no formato 'records'
    (lista de objetos).
    """
    if N8N_URL == "URL_N8N_NAO_CONFIGURADA":
        return json.dumps({"error": "Configuração Pendente: A variável N8N_WEBHOOK_URL não foi definida em .env"})
        
    try:
        df = pd.read_csv(StringIO(csv_data))
        # Retorna lista de objetos JSON para processamento no N8N
        return df.to_json(orient="records", force_ascii=False)
    except Exception as e:
        # Erro de leitura do CSV (pode ser problema de encoding ou formato básico)
        return json.dumps({"error": f"Erro fatal ao converter CSV para JSON: {str(e)}"})

def enviar_para_n8n(json_data: str) -> dict:
    """
    Envia JSON string para o N8N e retorna a resposta JSON.
    """
    try:
        # O N8N espera o JSON string dentro de uma chave 'json' no corpo da requisição
        # Garante que o conteúdo seja enviado como string
        response = requests.post(N8N_URL, data={"json": json_data}, timeout=TIMEOUT)
        response.raise_for_status()
        
        # Tenta retornar a resposta como um dict. A resposta deve ser a tabela final
        return response.json()
        
    except requests.exceptions.RequestException as e:
        return {"error": f"ERRO de requisição ao N8N: {str(e)}"}
    except json.JSONDecodeError:
        return {"error": f"Resposta do N8N não é um JSON válido. Resposta recebida: {response.text[:200]}..."}
    