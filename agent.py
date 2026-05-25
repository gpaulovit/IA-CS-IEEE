import os
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("Erro: A variável de ambiente GEMINI_API_KEY não foi configurada no terminal.")
    sys.exit(1)

client = genai.Client()

try:
    with open("system_prompt.txt", "r", encoding="utf-8") as f:
        system_prompt = f.read()
except FileNotFoundError:
    print("Erro: Arquivo 'system_prompt.txt' não encontrado.")
    sys.exit(1)

chat = client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(
        system_instruction=system_prompt,
    )
)

print("=====================================================")
print(" ZARATRUSTA INICIADO - Professor de Bancos de Dados")
print(" Digite 'sair' para encerrar a sessão.")
print("=====================================================\n")

while True:
    entrada = input("Você: ").strip()
    
    if entrada.lower() == "sair":
        print("\nSessão encerrada. Bons estudos!")
        break
    
    if not entrada:
        continue

    try:
        resposta = chat.send_message(entrada)
        print(f"\nZaratrusta: {resposta.text}\n")
    except Exception as e:
        print(f"\n[Erro na API]: {e}\n")