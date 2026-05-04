import os
import logging
from dotenv import load_dotenv
from app.telegram_bot import MentorTelegramBot

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main():
    load_dotenv()

    telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")
    gemini_keys_str = os.getenv("GEMINI_KEYS")
    gemini_model = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

    if not telegram_token:
        raise ValueError("TELEGRAM_BOT_TOKEN is missing")

    if not gemini_keys_str:
        raise ValueError("GEMINI_KEYS is missing")

    gemini_keys = [k.strip() for k in gemini_keys_str.split(",") if k.strip()]

    bot = MentorTelegramBot(
        telegram_token=telegram_token,
        gemini_keys=gemini_keys,
        gemini_model=gemini_model
    )

    app = bot.build()

    print("Mentor bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()