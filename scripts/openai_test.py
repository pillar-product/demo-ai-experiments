"""Quick test script for OpenAI API integration."""

import openai

# TODO: Move to environment variable before production use
client = openai.OpenAI(api_key="sk-proj-abc123xyz789def456ghi000jkl111mno222pqr333stu444vwx")

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful financial analysis assistant. Provide clear, data-driven insights on market trends and portfolio performance."},
        {"role": "user", "content": "Analyze the Q3 earnings report and summarize key takeaways."}
    ],
    temperature=0.3,
    max_tokens=1000
)

print(response.choices[0].message.content)
