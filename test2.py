from gemini_service import get_reply

user_id = "test_user"

while True:
    msg = input("You: ")

    if msg.lower() == "exit":
        break

    reply = get_reply(user_id, msg)

    print("KodiBot:", reply)