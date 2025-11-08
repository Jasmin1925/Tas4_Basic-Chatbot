def chatbot_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hi there!"
    elif "how are you" in user_input:
        return "I'm just a bot,but I'm doing great! How about you?"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day"
    elif "your name" in user_input:
        return "I'm a simple chatbot created by Jasmin!"
    else:
        return "Sorry,I didn't understand that. Can you try again?"
print("Chatbot:Hello! Type 'bye' to end the chat.")
while True:
    user_message = input("You:")
    response = chatbot_response(user_message)
    print("Chatbot:", response)
    if "bye" in user_message.lower():
        break