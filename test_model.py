import os
from pathlib import Path

from dotenv import load_dotenv
from strands import Agent
from strands.models.litellm import LiteLLMModel

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")

api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY is not set. Add it to your .env file.")

model = LiteLLMModel(
    model_id="openrouter/openrouter/free",  # Kept exactly as requested by the task
    client_args={
        "api_key": api_key,
        "base_url": "https://openrouter.ai/api/v1",
    },
    params={"max_tokens": 256},
)

agent = Agent(model=model, tools=[])

result = agent("Respond with ONLY a single sentence. Do not think out loud. Do not explain your thought process. Say hello and state your model name directly.")
print(result)