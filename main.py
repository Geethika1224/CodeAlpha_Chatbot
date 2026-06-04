print("----------- CHATBOT -----------")

name = input("Enter Your Name: ")

print("Hello,", name)

print("\nYou Can Ask The Following Questions:")
print("1. Hi.")
print("2. How Are You?")
print("3. What Is Your Name?")
print("4. Who Created You?")
print("5. Help.")
print("6. Bye.\n")

while True:

    msg = input("You: ").lower()

    if "hi" in msg:
        print("Bot: Hello.")

    elif "how are you" in msg:
        print("Bot: I Am Fine. How About You?")

        reply = input("You: ").lower()

        if "good" in reply:
            print("Bot: That Is Nice To Hear.")

        elif "fine" in reply:
            print("Bot: Glad To Know That.")

        elif "great" in reply:
            print("Bot: Wonderful.")

        elif "okay" in reply:
            print("Bot: Good To Know.")

        elif "not good" in reply:
            print("Bot: I Hope Everything Gets Better Soon.")

        elif "bad" in reply:
            print("Bot: Sorry To Hear That.")

        else:
            print("Bot: Thank You For Sharing.")

    elif "name" in msg:
        print("Bot: I Am A Python Chatbot.")

    elif "who created you" in msg:
        print("Bot: I Was Created Using Python.")

    elif "help" in msg:
        print("Bot: You Can Ask Questions Like 'Hi.', 'How Are You?', 'What Is Your Name?', And 'Bye.'")

    elif "bye" in msg:
        print("Bot: Goodbye.")
        break

    else:
        print("Bot: Sorry, I Could Not Understand Your Message.")