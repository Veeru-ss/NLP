# chatbot.py

def simple_chatbot():
    """
    A simple rule-based chatbot that greets the user and responds to a few key phrases.
    """
    # Greet the user
    print("Hello! I am a simple chatbot. You can ask me about the time, weather, or just say 'hi' or 'bye'.")
    print("Type 'quit' to exit.")

    while True:
        # Get user input and convert it to lowercase for easier matching
        user_input = input("You: ").lower()

        if "hi" in user_input or "hello" in user_input:
            print("Chatbot: Hello there! How can I help you?")
        elif "how are you" in user_input:
            print("Chatbot: I am doing great, thank you for asking!")
        elif "weather" in user_input:
            print("Chatbot: I'm not connected to the internet, so I can't tell you the current weather. Try asking me something else!")
        elif "time" in user_input:
            print("Chatbot: I don't have a clock, but I'm sure it's a good time to chat!")
        elif "quit" in user_input or "bye" in user_input:
            print("Chatbot: Goodbye! It was nice chatting with you.")
            break # Exit the loop and end the conversation
        else:
            print("Chatbot: I'm sorry, I don't understand that. Can you rephrase?")

# Run the chatbot function
if __name__ == "__main__":
    simple_chatbot()
