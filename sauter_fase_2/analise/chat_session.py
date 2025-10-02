# csv_uploader_n8n/analise/chat_session.py
import json
from .agente_analise import agente_analise_ia

def start_chat_session(json_data: str):
    """
    Loop de perguntas/respostas usando o agente de análise.
    """
    try:
        # Tenta carregar a string JSON
        dados = json.loads(json_data) 
        print("\n📊 Tabela de dados (resposta do N8N) carregada com sucesso.")
    except Exception as e:
        print(f"Erro ao ler JSON da resposta do N8N: {str(e)}")
        return

    print("\nDigite suas perguntas sobre a tabela processada (ou 'sair' para encerrar).")

    while True:
        pergunta = input("\nPergunta: ")
        if pergunta.lower() == "sair":
            break

        # Estrutura o prompt para o agente
        prompt = f"""
        Tabela JSON do N8N:
        {json.dumps(dados, ensure_ascii=False, indent=2)}

        Pergunta do usuário:
        {pergunta}
        """

        try:
            resposta = agente_analise_ia.run(prompt)
            print(f"\n💡 Resposta:\n{resposta}")
        except Exception as e:
            print(f"Erro ao obter resposta: {str(e)}")