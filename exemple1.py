import requests 
import json

url = "http://localhost:11434/api/chat"

data = {
    "model": "llama3.2",
    "prompt": "Què diu la segona llei de newton"
}

response = requests.post(url, json = data, stream = True)

if response.status_code == 200:

    for line in response.iter_lines():
        if line:
            resultat = json.loads(line.decode("utf-8"))
            text = resultat.get("response", "")
            print(text, end="", flush=True)
else:
    print("Error: ", response.status_code, response.text)