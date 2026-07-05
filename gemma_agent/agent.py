from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm

root_agent = Agent(
    model=LiteLlm(model="ollama_chat/gemma4:e2b"),
    name="gemma_agent",
    description="Simple local assistant powered by Gemma 4 via Ollama.",
    instruction="You are a helpful assistant. Keep answers short and clear.",
)
