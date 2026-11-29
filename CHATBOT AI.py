print("Customer Support Chatbot")
print("Type 'bye' to exit")

while True:
    
    user = input("\nYou: ").lower()

    if user == "hello" :
        print("Bot: Hello! How can I help you?")

    elif "product" in user:
        print("Bot: We provide electronics and accessories.")

    elif "price" in user:
        print("Bot: Prices depend on the product selected.")

    elif "delivery" in user:
        print("Bot: Delivery takes 3 to 5 working days.")

    elif "payment" in user:
        print("Bot: We accept UPI, cards, and net banking.")

    elif "bye" in user:
        print("Bot: Thank you for visiting!")
        break

    else:
        print("Bot: Sorry, I did not understand.")
