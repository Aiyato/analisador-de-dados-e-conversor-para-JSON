#Etapa 1.
import json
from contato_ao_llm import recebe_linha_e_retorna_json


lista_de_resenhas = []

with open("Resenhas_App_ChatGPT.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        lista_de_resenhas.append(linha.strip())
#Etapa 2 e 3
lista_de_resenhas_json = []

for resenha in lista_de_resenhas:
    resenha_json = recebe_linha_e_retorna_json(resenha)
    resenha_json = resenha_json.strip()
    if resenha_json.startswith('```json'):
        resenha_json = resenha_json[7:].strip()
    if resenha_json.endswith('```'):
        resenha_json = resenha_json[:-3].strip()
    resenha_dict = json.loads(resenha_json)
    lista_de_resenhas_json.append(resenha_dict)
def contador_e_juntador(lista_de_dicionarios):
    contador_positivas = 0
    contador_negativas = 0
    contador_neutras = 0
    lista_de_dicionarios_str = []
    for dicionario in lista_de_dicionarios:
        if dicionario['avaliacao'] == 'positiva':
            contador_positivas += 1
        elif dicionario['avaliacao'] == 'negativa':
            contador_negativas += 1
        else:
            contador_neutras += 1
        lista_de_dicionarios_str.append(str(dicionario))
    textos_unidos = "######".join(lista_de_dicionarios_str)
    return contador_positivas, contador_negativas, contador_neutras, textos_unidos
pos, neg, neut, textos = contador_e_juntador(lista_de_resenhas_json)
print(f"positivas: {pos}\n")
print(f"negativas: {neg}\n")
print(f"neutras: {neut}\n")
print(textos)
