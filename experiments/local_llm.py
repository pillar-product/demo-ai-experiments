"""Local LLM inference via Ollama — for air-gapped environments."""

import openai

# Ollama exposes OpenAI-compatible API on localhost
client = openai.OpenAI(
    api_key="not-needed",
    base_url="http://localhost:11434/v1"
)

response = client.chat.completions.create(
    model="llama3.1:8b",
    messages=[
        {"role": "system", "content": "You are a helpful assistant running locally."},
        {"role": "user", "content": "Explain the difference between GDP and GNP in simple terms."}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
