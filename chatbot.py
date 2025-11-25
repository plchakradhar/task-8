print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("🤖 Chatbot: Goodbye!")
        break

    elif "hello" in user or "hi" in user:
        print("🤖 Chatbot: Hi! How can I help you?")

    elif "name" in user:
        print("🤖 Chatbot: I am a simple rule-based chatbot.")

    elif "help" in user:
        print("🤖 Chatbot: I can answer greetings and basic questions.")

    else:
        print("🤖 Chatbot: Sorry, I didn't understand.")