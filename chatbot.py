def chatbot():
    while True:
        message = input("You: ").lower()
        if message == "hello":
            print("Bot: Hi!")
        elif message == "good morning":
                    print("Bot: good morning! have a nice day!")
        elif message == "how are you":
            print("Bot: I'm fine, thanks!")
        elif message=="what is your name":
            print("Bot:I'm python Bot!")
        elif message=="thank you":
            print("Bot:You 're welcome!")
        elif message=="bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I don't understand.")
chatbot()