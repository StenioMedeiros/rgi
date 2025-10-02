from google.adk.agents import Agent
from sauter_fase_2.agente.agente_orquestrador import run_pipeline
import yaml  # substitui root_agent_yaml

def root_entrypoint(csv_content: str):
    print("🚀 Agente Raiz ativado. Enviando arquivo ao N8N...")
    run_pipeline(csv_content)
    return {"status": "success", "message": "Pipeline enviado ao N8N e análise iniciada."}

# Função simples para carregar YAML
def load_yaml_config(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

# carregar config do YAML
config = load_yaml_config("root_agent.yaml")

root_agent = Agent(
    name=config.get("name", "sauter_fase_2"),
    model=config.get("model", "gemini-2.0-flash"),
    description=config.get("description", ""),
    instruction=config.get("instruction", ""),
    entrypoint=root_entrypoint  # ENTRYPOINT definido no Python, não no YAML
)


