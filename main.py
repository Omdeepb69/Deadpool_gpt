from llama_cpp import Llama

llm = Llama(model_path="deadpool_gpt2-Q4_K.gguf")

history_list = []

print("Deadpool Bot is online! Type 'quit', 'exit', or 'bye' to stop.")

while True:
    user = input("You: ")
    
    if user.lower() in ["quit", "exit", "bye"]:
        print("Deadpool: Later, nerd!")
        break

    history_list.append(f"User: {user}\nDeadpool:")

    prompt = "\n".join(history_list[-4:])

    output = llm(
        prompt,
        max_tokens=128,       
        temperature=0.9,      
        top_p=0.95,           
        stop=["\n", "User:"]  
    )["choices"][0]["text"]

    reply = output.strip().split("\n")[0]

    print("Deadpool:", reply)

    history_list.append(reply)

    if len(history_list) > 8:
        history_list = history_list[-8:]


# Notebook link : https://colab.research.google.com/drive/1tbPQBu2eH0wpPie-0Clj4bD9PqS3sa2_?usp=sharing