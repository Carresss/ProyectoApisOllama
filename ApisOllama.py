import requests 

url = "http://localhost:11434/api/chat"

historial = [
        {
            "role":"system",
            "content":"Ets l'assistent d'una tenda de bicicletes. Respon en català de forma breu i útil."
        }
]
def crida_chat(historial):
    response = requests.post(url, json = { 
        "model": "qwen3:4b",
        "messages": historial,
        "stream": False,
        },
        timeout = 120,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]

print("Xat iniciat (escriu SORTIR per tornar al menú):")

while True:
    text = input("Tu; ")
    if text.strip().upper() == "SORTIR":
        break 
    historial.append({"role":"user", "content": text})
    resposta = crida_chat(historial)
    historial.append({"role": "assistant", "content":resposta})

