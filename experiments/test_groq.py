"""Testing Groq API for fast inference — evaluating as alternative provider."""

from groq import Groq

client = Groq(api_key="gsk_fake_key_for_demo_purposes_only_12345")

response = client.chat.completions.create(
    model="llama-3.1-70b-versatile",
    messages=[
        {"role": "system", "content": "You are a concise assistant. Answer in 2-3 sentences max."},
        {"role": "user", "content": "What are the key risk factors for sovereign wealth fund investments in 2024?"}
    ],
    temperature=0.2,
    max_tokens=500
)

print(f"Model: {response.model}")
print(f"Response: {response.choices[0].message.content}")
print(f"Tokens: {response.usage.total_tokens}")
