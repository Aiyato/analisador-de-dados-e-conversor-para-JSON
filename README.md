# Analisador de Dados e Conversor para JSON

Projeto feito como parte do curso **Python: Inteligência Artificial Aplicada** da Alura.  
Esse script recebe resenhas de aplicativos em formato de texto e usa IA para gerar um JSON estruturado com informações relevantes.

---

## 📌 Sobre

Esse projeto lê uma linha de resenha e converte para JSON com os campos:

- **usuario**: nome do usuário que fez a resenha  
- **resenha_original**: texto original da resenha  
- **resenha_pt**: tradução da resenha para português  
- **avaliacao**: classificação da resenha (positiva, negativa ou neutra)

---

## 🧠 Funcionalidades

- Leitura de resenhas em formato de texto  
- Análise de linguagem natural com IA (local)  
- Gera JSON estruturado automaticamente  

---

## 🛠 Como usar

1. Clone o repositório
   ```bash
   git clone https://github.com/Aiyato/analisador-de-dados-e-conversor-para-JSON.git

Entre na pasta

cd analisador-de-dados-e-conversor-para-JSON

Ative seu ambiente virtual e instale as dependências

python -m venv .venv
.venv\Scripts\Activate
pip install -r requirements.txt

Execute o script

python desafio_final.py
📁 Estrutura do projeto
📦analisador-de-dados-e-conversor-para-JSON
 ┣ 📜desafio_final.py
 ┣ 📜Resenhas_App_ChatGPT.txt
 ┣ 📜README.md
 ┗ 📂.venv
📌 Observações

Esse projeto usa IA localmente via LM Studio ou outro modelo de linguagem instalado localmente, garantindo privacidade dos dados e independência de APIs externas.

🏁 Resultado Esperado

Ao rodar o script, ele mostra no console um JSON como:

{
  "usuario": "Safoan Riyad",
  "resenha_original": "J this is a positive review for the app",
  "resenha_pt": "Esta é uma resenha positiva para o aplicativo",
  "avaliacao": "positiva"
}
📫 Contato

Se quiser me chamar para trocar ideias, segue meu GitHub 🙂
