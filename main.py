from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/webhook")
def verify_webhook(request: Request):
    if request.query_params.get("hub.verify_token") == "kodibot_secret_123":
        return int(request.query_params.get("hub.challenge"))
    return "Invalid verification token"

import requests

# Paste your values from Meta API Setup page
ACCESS_TOKEN = "EAAxxxxxxxxxxxx" # Temporary token works for testing
PHONE_NUMBER_ID = "1138737005982873" # I got this from your logs

@app.post("/webhook")
async def receive_message(request: Request):
    data = await request.json()
    print("New WhatsApp message:", data)
    
    try:
        value = data['entry'][0]['changes'][0]['value']
        if 'messages' in value:
            message = value['messages'][0]
            from_number = message['from'] # 254758376410
            text = message['text']['body'] # "Hi"
            
            # Send reply
            url = f"https://graph.facebook.com/v25.0/{PHONE_NUMBER_ID}/messages"
            headers = {
                "Authorization": f"Bearer {ACCESS_TOKEN}",
                "Content-Type": "application/json"
            }
            payload = {
                "messaging_product": "whatsapp",
                "to": from_number,
                "text": {"body": f"KodiBot here from Eldoret! You said: {text}"}
            }
            requests.post(url, headers=headers, json=payload)
            print(f"Replied to {from_number}")
            
    except Exception as e:
        print(f"Error handling message: {e}")
    
    return {"status": "ok"}

@app.get("/")
def home():
    return {"message": "KodiBot is running from Eldoret and ready to receive WhatsApp messages!"}