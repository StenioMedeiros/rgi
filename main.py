from sauter_fase_2.agente.agente_orquestrador import run_pipeline
from dotenv import load_dotenv
load_dotenv()
if __name__ == "__main__":
    with open("SAUTER TESTE VÁLIDO - INPUT.csv", "r", encoding="utf-8") as f:
        csv_content = f.read()

    resposta = run_pipeline(csv_content)
    print(" Resposta do N8N:")
    print(resposta)