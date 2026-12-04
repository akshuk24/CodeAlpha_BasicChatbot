
# Basic Chatbot
# CodeAlpha Python Internship - Task 3

def chatbot():
    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("Bot: Hello! I am your chatbot.")
    print("Bot: You can say hello, ask how are you, or say bye.")

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input == "hello":
            print("Bot: Hello! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I am fine! Thank you for asking.")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Start chatbot
chatbot()
