from apscheduler.schedulers.asyncio import AsyncIOScheduler


class ReminderScheduler:
    def __init__(self, telegram_app):
        self.telegram_app = telegram_app
        self.scheduler = AsyncIOScheduler()

    def start(self):
        self.scheduler.start()

    def add_daily_reminder(self, chat_id: int, hour: int, minute: int):
        self.scheduler.add_job(
            self.send_daily_reminder,
            trigger="cron",
            hour=hour,
            minute=minute,
            args=[chat_id],
            id=f"daily_reminder_{chat_id}",
            replace_existing=True,
        )

    async def send_daily_reminder(self, chat_id: int):
        await self.telegram_app.bot.send_message(
            chat_id=chat_id,
            text=(
                "Your 15-Minute Mentor session is ready.\n\n"
                "Use /today to continue."
            )
        )