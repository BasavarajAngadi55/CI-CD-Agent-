# Simple Gemma 4 Agent (ADK)

Local agent using Ollama `gemma4:e2b`, with a web UI via Google ADK.

```bash
pip install -r requirements.txt
export OLLAMA_API_BASE=http://localhost:11434
adk web .
```

Open **http://localhost:8000** and chat with the agent.

CLI option: `adk run gemma_agent`

Push to GitHub to trigger CI/CD automatically via GitHub Actions.

hip
