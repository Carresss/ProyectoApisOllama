import ollama 

response = ollama.generate(
    model = "llama3.2",
    prompt = "Què diu la segona llei de newton"
)

print(response)