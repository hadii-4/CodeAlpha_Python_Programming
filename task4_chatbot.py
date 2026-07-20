print("--- Simple Rule-Based Chatbot ---")
print("Type your message below. Type 'bye' or 'exit' to stop the chat.\n")

while True:
    # Taking input from the user and cleaning it up
    user_message = input("You: ").lower().strip()
    
    # Checking exit condition first
    if user_message == "bye" or user_message == "exit":
        print("Chatbot: Goodbye! Have a nice day.")
        break
        
    # Matching predefined rules using simple if-elif
    elif "hello" in user_message or "hi" in user_message:
        print("Chatbot: Hi! How can I help you today?")
        
    elif "how are you" in user_message:
        print("Chatbot: I'm fine, thanks! What about you?")
        
    elif "your name" in user_message:
        print("Chatbot: I am a basic Python chatbot built for CodeAlpha internship.")
        
    elif "what is python" in user_message:
        print("Chatbot: Python is a popular, beginner-friendly programming language!")

    # --- New Questions Added Below ---
    elif "weather" in user_message:
        print("Chatbot: I don't have internet access right now, but I hope it's pleasant outside!")

    elif "time" in user_message:
        print("Chatbot: I am just a simple script, so I don't keep track of the real-world time.")

    elif "help" in user_message:
        print("Chatbot: Sure! You can ask me about Python, my name, the weather, or just say hello.")

    elif "thank you" in user_message or "thanks" in user_message:
        print("Chatbot: You're welcome! Happy to help.")
    # ---------------------------------
        
    else:
        # Fallback if the bot doesn't match any keyword
        print("Chatbot: Sorry, I am a simple bot and didn't quite understand that.")
        
    print("-----------------------------------")