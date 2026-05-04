from typing import Any


class MemoryService:
    def __init__(self, memory_repository):
        self.memory_repository = memory_repository

    def record_user_message(
        self,
        user_id: int,
        telegram_chat_id: int,
        message_text: str,
        course_key: str | None = None,
        lesson_day: int | None = None,
    ) -> None:
        self.memory_repository.save_message(
            user_id=user_id,
            telegram_chat_id=telegram_chat_id,
            role="user",
            message_text=message_text,
            course_key=course_key,
            lesson_day=lesson_day,
        )

    def record_bot_message(
        self,
        user_id: int,
        telegram_chat_id: int,
        message_text: str,
        course_key: str | None = None,
        lesson_day: int | None = None,
    ) -> None:
        self.memory_repository.save_message(
            user_id=user_id,
            telegram_chat_id=telegram_chat_id,
            role="assistant",
            message_text=message_text,
            course_key=course_key,
            lesson_day=lesson_day,
        )

    def apply_ai_memory_updates(
        self,
        user_id: int,
        memory_updates: list[dict[str, Any]],
    ) -> None:
        cleaned = []

        for item in memory_updates:
            key = item.get("key") or item.get("memory_key")
            value = item.get("value") or item.get("memory_value")

            if not key or not value:
                continue

            # Avoid saving useless or overly temporary memory.
            if len(value.strip()) < 10:
                continue

            cleaned.append({
                "key": self._normalize_key(key),
                "value": value.strip(),
                "type": item.get("type", "pattern"),
                "importance": int(item.get("importance", 3)),
                "source": item.get("source", "ai_extracted"),
            })

        if cleaned:
            self.memory_repository.bulk_upsert_memory(user_id, cleaned)

    def get_context_for_ai(
        self,
        user_id: int,
        recent_message_limit: int = 6,
        memory_limit: int = 10,
    ) -> dict:
        memories = self.memory_repository.get_relevant_memory(
            user_id=user_id,
            limit=memory_limit,
        )

        recent_messages = self.memory_repository.get_recent_messages(
            user_id=user_id,
            limit=recent_message_limit,
        )

        return {
            "long_term_memory": memories,
            "recent_messages": recent_messages,
        }

    def format_memory_for_prompt(self, context: dict) -> str:
        long_term_memory = context.get("long_term_memory", [])
        recent_messages = context.get("recent_messages", [])

        sections = []

        if long_term_memory:
            sections.append("Long-term coaching memory:")
            for memory in long_term_memory:
                sections.append(
                    f"- [{memory['memory_type']}, importance {memory['importance']}] "
                    f"{memory['memory_key']}: {memory['memory_value']}"
                )

        if recent_messages:
            sections.append("\nRecent conversation:")
            for message in recent_messages:
                sections.append(
                    f"- {message['role']}: {message['message_text']}"
                )

        return "\n".join(sections).strip()

    def _normalize_key(self, key: str) -> str:
        return (
            key.strip()
            .lower()
            .replace(" ", "_")
            .replace("-", "_")
        )