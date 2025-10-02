# csv_uploader_n8n/analise/agente_analise.py
from google.adk.agents import Agent

agente_analise_ia = Agent(
    name="agente_analista",
    model="gemini-2.0-flash",
    description="Agente que responde perguntas com base em dados de tabela JSON processados pelo N8N.",
    instructions="""
    Você recebeu uma tabela de dados JSON que é o resultado final processado pelo N8N.
    Sua única tarefa é responder perguntas do usuário **exclusivamente** com base nesse conteúdo JSON.
    Se não for possível responder, diga: "Esta informação não pode ser determinada a partir dos dados de tabela fornecidos."
    """
)