# TASK 4: Basic Rule-Based Chatbot

def get_response(user_input):
    user_input = user_input.lower().strip()

    # Greetings
    if user_input in ["hello", "hi", "hey"]:
        return "Hi!"

    # Asking about chatbot
    elif user_input in ["how are you", "how are you?"]:
        return "I'm fine, thanks!"

    # Asking name
    elif user_input in ["what is your name", "who are you"]:
        return "I'm a simple rule-based chatbot."

    # Help
    elif user_input in ["help", "what can you do"]:
        return "I can respond to greetings and simple questions."

    # Exit condition
    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye!"

    # Default response
    else:
        return "Sorry, I don't understand that."


def chatbot():
    print("Chatbot: Hi! I'm your chatbot. Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print("Chatbot:", response)

        # Stop the loop if user wants to exit
        if user_input.lower().strip() in ["bye", "exit", "quit"]:
            break


# Run the chatbot
if __name__ == "__main__":
    chatbot()