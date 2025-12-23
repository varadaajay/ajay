from chains.chat_chain import create_chain

def main():
    print("🤖 AI Chatbot (LangChain + Ollama)")
    print("Type 'exit' to quit\n")

    chain = create_chain()

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("👋 Goodbye!")
            break

        response = chain.invoke({"question": user_input})
        print("Bot:", response)
        print("-" * 40)

if __name__ == "__main__":
    main()
