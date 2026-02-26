from openai import OpenAI

client_openai = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio",
)

def recebe_linha_e_retorna_json(Linha):
    resposta_do_llm = client_openai.chat.completions.create(
        model="google/gemma-3n-e4b",
        messages=[
            {"role": "system",
             "content": """você é um especialista em analise de dados e conversao de dados para JSON.
            Voce recebera uma linha de texto que e uma resenha de um aplicativo em um marketplace online.
            eu quero que voce analise essa resenha e me retorne um JSON com as seguintes chaves:
            - 'usuario': o nome do usuario que fez a resenha
            - 'resenha_original': a resenha original que voce recebeu
            - 'resenha_pt': a resenha traduzida para o portugues
            -'avaliacao': uma avaliacao se essa resenha foi 'positiva', 'negativa' ou 'neutra' (apenas uma dessas opcoes)
            
            exemplo de entrada:
            '53409593$Safoan Riyad$J this is a positive review for the app'
            exemplo de saida:
            {
                "usuario": "Safoan Riyad",
                "resenha_original": "J this is a positive review for the app",
                "resenha_pt": "Esta é uma resenha positiva para o aplicativo",
                "avaliacao": "positiva"
            }
            regra importante: voce deve retornar apenas o JSON, sem nenhum outro texto alem  do JSON.
            """},
            {"role": "user",
             "content": f"resenha:{Linha}"}
        ],
        temperature=0.0,
    )

    resposta = resposta_do_llm.choices[0].message.content.replace("```json", "").replace("```", "")
    print(resposta)
    return (resposta)