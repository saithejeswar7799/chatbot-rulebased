# Task 8: Rule-based Chatbot using if-else

print("Hello! I am ChatBot 🤖. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        print("ChatBot: Hello there! How can I help you?")
    
    elif "your name" in user_input:
        print("ChatBot: I am a simple rule-based chatbot.")
    
    elif "how are you" in user_input:
        print("ChatBot: I'm just a program, but I'm doing great! How about you?")
    
    elif "bye" in user_input:
        print("ChatBot: Goodbye! Have a nice day! 👋")
        break
    
    elif "help" in user_input:
        print("ChatBot: I can answer basic questions like greetings, my name, or how I'm doing.")
    
    else:
        print("ChatBot: Sorry, I don’t understand that yet.")

