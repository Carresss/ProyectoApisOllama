import ollama 

response = ollama.chat(
    model = "llama3.2",
    messages = [
        {"role": "user",
         "content":"Diguem els dies de la setmana"}
    ]
)

print(response["message"]["content"])