import logging
import requests
import time

# Logging setup
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Telegram Bot Token
TOKEN = "8472786479:AAEepx3F9j84gS8n69HCLPDEvpmiXFnvvgE"   # <-- এখানে নিজের BotFather থেকে নেওয়া টোকেন বসাও
URL = f"https://api.telegram.org/bot{TOKEN}/"

# Get updates from Telegram
def get_updates(offset=None):
    try:
        params = {"timeout": 100, "offset": offset}
        resp = requests.get(URL + "getUpdates", params=params, timeout=120)
        return resp.json()
    except Exception as e:
        logger.error(f"Error getting updates: {e}")
        return {}

# Send message to user
def send_message(chat_id, text):
    try:
        params = {"chat_id": chat_id, "text": text}
        requests.post(URL + "sendMessage", params=params, timeout=10)
    except Exception as e:
        logger.error(f"Error sending message: {e}")

# Main loop
def main():
    logger.info("Bot is running...")
    offset = None
    while True:
        updates = get_updates(offset)
        for update in updates.get("result", []):
            if "message" in update:
                chat_id = update["message"]["chat"]["id"]
                # এখানে auto-reply message
                send_message(chat_id, "🤖 Please wait, Nahid will reply when he comes online.")
                logger.info(f"Replied to chat_id {chat_id}")
                offset = update["update_id"] + 1
        time.sleep(1)

if __name__ == "__main__":
    main()
