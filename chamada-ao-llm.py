from openai import OpenAI

client_openai = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    
    api_key="lm-studio",
)


resposta_do_llm = client_openai.chat.completions.create(
    model="google/gemma-3n-e4b",
    messages=[
        {"role": "system", "content": "você é um assistente útil e prestativo."},
        {"role": "user", "content": "o que e A IA generativa?"}

    ],
    temperature=1.0,
    max_tokens=300,

    
    
)
print(resposta_do_llm.choices[0].message.content)