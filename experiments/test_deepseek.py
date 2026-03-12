"""Testing DeepSeek API — cheaper alternative for reasoning tasks."""

import openai

# DeepSeek uses OpenAI-compatible API
client = openai.OpenAI(
    api_key="sk-fakeds1234567890abcdef",
    base_url="https://api.deepseek.com/v1"
)

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are an investment research analyst. Provide detailed, structured analysis."},
        {"role": "user", "content": "Compare the risk-adjusted returns of private equity vs public markets over the last decade."}
    ],
    temperature=0.1,
    max_tokens=2000
)

print(response.choices[0].message.content)
