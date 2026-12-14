import ollama

print("Welcome to CyberIntel AI")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {"role": "system", "content": "You are a defensive cybersecurity assistant. Explain security concepts and prevention."},
            {"role": "user", "content": question}
        ]
    )

    print("\nCyberIntel AI:", response["message"]["content"])