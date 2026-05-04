from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from app.course_loader import CourseLoader
from app.mentor_engine import MentorEngine
from app.safety_engine import SafetyEngine

from app.db import Database
from app.user_repository import UserRepository
from app.memory_repository import MemoryRepository
from app.memory_service import MemoryService

class MentorTelegramBot:
    def __init__(self, telegram_token: str, gemini_keys: list[str], gemini_model: str):
        self.telegram_token = telegram_token

        self.db = Database()
        self.user_repository = UserRepository(self.db)
        self.memory_repository = MemoryRepository(self.db)
        self.memory_service = MemoryService(self.memory_repository)

        self.course_loader = CourseLoader("courses")
        self.mentor_engine = MentorEngine(api_keys=gemini_keys, model_name=gemini_model)
        self.safety_engine = SafetyEngine()

        self.active_course_file = "personal_mastery_14_days.xml"

        self.user_state = {}

    def build(self):
        app = Application.builder().token(self.telegram_token).post_init(self.post_init).build()

        app.add_handler(CommandHandler("start", self.start))
        app.add_handler(CommandHandler("today", self.today))
        app.add_handler(CommandHandler("progress", self.progress))
        app.add_handler(CommandHandler("memory", self.memory))
        app.add_handler(CommandHandler("remember", self.remember))
        app.add_handler(CommandHandler("forget", self.forget))
        app.add_handler(CommandHandler("reset", self.reset))

        app.add_handler(MessageHandler(filters.Regex("^📖 Today's Lesson$"), self.today))
        app.add_handler(MessageHandler(filters.Regex("^📈 Progress$"), self.progress))
        app.add_handler(MessageHandler(filters.Regex("^🧠 Memory$"), self.memory))
        app.add_handler(MessageHandler(filters.Regex("^🔄 Reset$"), self.reset))

        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
        return app

    def get_main_menu(self):
        keyboard = [
            ["📖 Today's Lesson", "📈 Progress"],
            ["🧠 Memory", "🔄 Reset"]
        ]
        return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, is_persistent=True)

    async def post_init(self, application: Application):
        await application.bot.set_my_commands([
            ("start", "🚀 Start the 15-Minute Mentor"),
            ("today", "📖 Get today's lesson"),
            ("progress", "📈 Check your course progress"),
            ("memory", "🧠 View your coaching memory"),
            ("reset", "🔄 Reset current course progress"),
        ])

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id

        self.user_state[user_id] = {
            "course_file": self.active_course_file,
            "current_day": 1,
            "awaiting": "course_start",
            "last_lesson": None,
            "scores": [],
        }

        await update.message.reply_text(
            "Welcome. I am your 15-Minute Mentor.\n\n"
            "Current course: Personal Mastery - 14 days.\n\n"
            "Use the menu below to begin today's lesson.",
            reply_markup=self.get_main_menu()
        )

    async def today(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        db_user = self._get_or_create_current_user(update)

        telegram_user_id = update.effective_user.id

        if telegram_user_id not in self.user_state:
            self.user_state[telegram_user_id] = {
                "course_file": self.active_course_file,
                "current_day": 1,
                "awaiting": "lesson_response",
                "last_lesson": None,
                "scores": [],
            }

        state = self.user_state[telegram_user_id]

        course = self.course_loader.load_course(state["course_file"])
        lesson = self.course_loader.get_lesson_by_day(course, state["current_day"])

        memory_context = self.memory_service.get_context_for_ai(
            user_id=db_user["id"],
            recent_message_limit=6,
            memory_limit=10,
        )

        memory_context_text = self.memory_service.format_memory_for_prompt(memory_context)

        state["last_lesson"] = lesson
        state["awaiting"] = "lesson_response"

        intro = self.mentor_engine.build_lesson_intro(
            lesson=lesson,
            memory_context_text=memory_context_text,
        )

        self.memory_service.record_bot_message(
            user_id=db_user["id"],
            telegram_chat_id=update.effective_chat.id,
            message_text=intro,
            course_key=course["id"],
            lesson_day=lesson["day"],
        )

        await update.message.reply_text(intro)

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        db_user = self._get_or_create_current_user(update)

        telegram_user_id = update.effective_user.id
        chat_id = update.effective_chat.id
        user_message = update.message.text

        if telegram_user_id not in self.user_state:
            await self.start(update, context)
            return

        state = self.user_state[telegram_user_id]

        course = self.course_loader.load_course(state["course_file"])
        safety_profile = course.get("safety_profile", {})

        lesson = state.get("last_lesson")
        lesson_day = lesson["day"] if lesson else None

        self.memory_service.record_user_message(
            user_id=db_user["id"],
            telegram_chat_id=chat_id,
            message_text=user_message,
            course_key=course["id"],
            lesson_day=lesson_day,
        )

        if self.safety_engine.detect_crisis(user_message, safety_profile):
            crisis_reply = self.safety_engine.crisis_response()

            self.memory_service.record_bot_message(
                user_id=db_user["id"],
                telegram_chat_id=chat_id,
                message_text=crisis_reply,
                course_key=course["id"],
                lesson_day=lesson_day,
            )

            self.memory_repository.upsert_memory(
                user_id=db_user["id"],
                memory_key="safety_crisis_language_detected",
                memory_value="User message triggered crisis-language detection. Future responses should prioritize safety and supportive escalation.",
                memory_type="safety_note",
                importance=5,
                source="safety_engine",
            )

            await update.message.reply_text(crisis_reply)
            return

        if not lesson:
            reply = "Use the '📖 Today's Lesson' button to start today's lesson."

            self.memory_service.record_bot_message(
                user_id=db_user["id"],
                telegram_chat_id=chat_id,
                message_text=reply,
                course_key=course["id"],
                lesson_day=None,
            )

            await update.message.reply_text(reply, reply_markup=self.get_main_menu())
            return

        memory_context = self.memory_service.get_context_for_ai(
            user_id=db_user["id"],
            recent_message_limit=6,
            memory_limit=10,
        )

        memory_context_text = self.memory_service.format_memory_for_prompt(memory_context)

        result = self.mentor_engine.evaluate_user_response(
            lesson=lesson,
            user_message=user_message,
            memory_context_text=memory_context_text,
        )

        self.memory_service.apply_ai_memory_updates(
            user_id=db_user["id"],
            memory_updates=result.get("memory_updates", []),
        )

        score = result.get("score", 0)
        state["scores"].append(score)

        reply = (
            f"{result.get('reply_to_user')}\n\n"
            f"Score: {score}/10\n\n"
            f"Corrected action:\n{result.get('corrected_action')}\n\n"
            f"{result.get('next_question')}"
        )

        self.memory_service.record_bot_message(
            user_id=db_user["id"],
            telegram_chat_id=chat_id,
            message_text=reply,
            course_key=course["id"],
            lesson_day=lesson["day"],
        )

        await update.message.reply_text(reply)

    async def progress(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id
        state = self.user_state.get(user_id)

        if not state:
            await update.message.reply_text("No progress found. Use /start first.")
            return

        scores = state.get("scores", [])
        avg_score = round(sum(scores) / len(scores), 1) if scores else 0

        await update.message.reply_text(
            f"Current day: {state['current_day']}\n"
            f"Completed responses: {len(scores)}\n"
            f"Average score: {avg_score}"
        )

    async def reset(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id

        self.user_state[user_id] = {
            "course_file": self.active_course_file,
            "current_day": 1,
            "awaiting": "course_start",
            "last_lesson": None,
            "scores": [],
        }

        await update.message.reply_text("Progress reset. Use '📖 Today's Lesson' to begin again.", reply_markup=self.get_main_menu())
    
    def _get_or_create_current_user(self, update: Update) -> dict:
        telegram_user = update.effective_user
        chat = update.effective_chat

        name = telegram_user.full_name if telegram_user else None

        return self.user_repository.get_or_create_user(
            telegram_user_id=telegram_user.id,
            telegram_chat_id=chat.id,
            name=name,
            timezone="Asia/Kolkata",
        )
    
    async def memory(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        db_user = self._get_or_create_current_user(update)

        memories = self.memory_repository.get_relevant_memory(
            user_id=db_user["id"],
            limit=15,
        )

        if not memories:
            await update.message.reply_text("No coaching memory stored yet.")
            return

        lines = ["Current coaching memory:\n"]

        for memory in memories:
            lines.append(
                f"- {memory['memory_key']} "
                f"({memory['memory_type']}, importance {memory['importance']}): "
                f"{memory['memory_value']}"
            )

        await update.message.reply_text("\n".join(lines))

    
    async def forget(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        db_user = self._get_or_create_current_user(update)

        if not context.args:
            await update.message.reply_text(
                "Please provide the memory key to forget.\n\n"
                "Example:\n/forget pattern_vague_goals"
            )
            return

        memory_key = context.args[0].strip().lower()

        self.memory_repository.deactivate_memory(
            user_id=db_user["id"],
            memory_key=memory_key,
        )

        await update.message.reply_text(
            f"I have forgotten this memory key: {memory_key}"
        )

    async def remember(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        db_user = self._get_or_create_current_user(update)

        if len(context.args) < 2:
            await update.message.reply_text(
                "Usage:\n"
                "/remember memory_key memory value here\n\n"
                "Example:\n"
                "/remember prefers_direct_coaching I respond better to direct accountability."
            )
            return

        memory_key = context.args[0].strip().lower()
        memory_value = " ".join(context.args[1:]).strip()

        self.memory_repository.upsert_memory(
            user_id=db_user["id"],
            memory_key=memory_key,
            memory_value=memory_value,
            memory_type="preference",
            importance=4,
            source="user_manual",
        )

        await update.message.reply_text(
            f"Saved memory:\n{memory_key}: {memory_value}"
        )