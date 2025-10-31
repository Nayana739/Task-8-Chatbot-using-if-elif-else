print("Welcome to ChatBot! Type 'exit' to end the chat.")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi there! How can I help you today?")
    elif user_input == "how are you":
        print("Bot: I'm just a bunch of code, but I'm doing great!")
    elif user_input == "what is your name":
        print("Bot: I'm a rule-based chatbot built with Python.")
    elif user_input == "bye":
        print("Bot: Goodbye! Have a great day!")
        break
    elif user_input == "help":
        print("Bot: You can say 'hello', ask my name, or say 'bye' to exit.")
    elif user_input == "exit":
        print("Bot: Chat ended. See you soon!")
        break
    else:
        print("Bot: Sorry, I didn't understand that. Try saying 'help'.")


