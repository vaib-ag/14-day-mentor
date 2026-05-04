from typing import Any


class MemoryRepository:
    def __init__(self, db):
        self.db = db

    def save_message(
        self,
        user_id: int,
        telegram_chat_id: int,
        role: str,
        message_text: str,
        course_key: str | None = None,
        lesson_day: int | None = None,
    ) -> None:
        query = """
        INSERT INTO conversation_messages (
            user_id,
            telegram_chat_id,
            role,
            message_text,
            course_key,
            lesson_day
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        with self.db.cursor() as cur:
            cur.execute(
                query,
                (
                    user_id,
                    telegram_chat_id,
                    role,
                    message_text,
                    course_key,
                    lesson_day,
                ),
            )

    def upsert_memory(
        self,
        user_id: int,
        memory_key: str,
        memory_value: str,
        memory_type: str = "pattern",
        importance: int = 3,
        source: str = "ai_extracted",
    ) -> None:
        importance = max(1, min(5, importance))

        query = """
        INSERT INTO coaching_memory (
            user_id,
            memory_key,
            memory_value,
            memory_type,
            importance,
            source,
            active,
            updated_at
        )
        VALUES (%s, %s, %s, %s, %s, %s, TRUE, NOW())
        ON CONFLICT (user_id, memory_key)
        DO UPDATE SET
            memory_value = EXCLUDED.memory_value,
            memory_type = EXCLUDED.memory_type,
            importance = GREATEST(coaching_memory.importance, EXCLUDED.importance),
            source = EXCLUDED.source,
            active = TRUE,
            updated_at = NOW()
        """

        with self.db.cursor() as cur:
            cur.execute(
                query,
                (
                    user_id,
                    memory_key,
                    memory_value,
                    memory_type,
                    importance,
                    source,
                ),
            )

    def bulk_upsert_memory(self, user_id: int, memory_updates: list[dict[str, Any]]) -> None:
        for item in memory_updates:
            memory_key = item.get("key") or item.get("memory_key")
            memory_value = item.get("value") or item.get("memory_value")

            if not memory_key or not memory_value:
                continue

            self.upsert_memory(
                user_id=user_id,
                memory_key=memory_key,
                memory_value=memory_value,
                memory_type=item.get("type", "pattern"),
                importance=int(item.get("importance", 3)),
                source=item.get("source", "ai_extracted"),
            )

    def get_relevant_memory(
        self,
        user_id: int,
        limit: int = 10,
        memory_types: list[str] | None = None,
    ) -> list[dict]:
        if memory_types:
            query = """
            SELECT
                memory_key,
                memory_value,
                memory_type,
                importance,
                updated_at
            FROM coaching_memory
            WHERE user_id = %s
              AND active = TRUE
              AND memory_type = ANY(%s)
            ORDER BY importance DESC, updated_at DESC
            LIMIT %s
            """

            params = (user_id, memory_types, limit)
        else:
            query = """
            SELECT
                memory_key,
                memory_value,
                memory_type,
                importance,
                updated_at
            FROM coaching_memory
            WHERE user_id = %s
              AND active = TRUE
            ORDER BY importance DESC, updated_at DESC
            LIMIT %s
            """

            params = (user_id, limit)

        with self.db.cursor() as cur:
            cur.execute(query, params)
            return list(cur.fetchall())

    def get_recent_messages(
        self,
        user_id: int,
        limit: int = 10,
    ) -> list[dict]:
        query = """
        SELECT
            role,
            message_text,
            course_key,
            lesson_day,
            created_at
        FROM conversation_messages
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT %s
        """

        with self.db.cursor() as cur:
            cur.execute(query, (user_id, limit))
            rows = list(cur.fetchall())

        return list(reversed(rows))

    def deactivate_memory(self, user_id: int, memory_key: str) -> None:
        query = """
        UPDATE coaching_memory
        SET active = FALSE,
            updated_at = NOW()
        WHERE user_id = %s
          AND memory_key = %s
        """

        with self.db.cursor() as cur:
            cur.execute(query, (user_id, memory_key))

    def save_daily_snapshot(
        self,
        user_id: int,
        enrollment_id: int | None,
        day_number: int | None,
        summary: str,
        key_patterns: str | None = None,
        next_recommendation: str | None = None,
    ) -> None:
        query = """
        INSERT INTO daily_memory_snapshots (
            user_id,
            enrollment_id,
            day_number,
            summary,
            key_patterns,
            next_recommendation
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        with self.db.cursor() as cur:
            cur.execute(
                query,
                (
                    user_id,
                    enrollment_id,
                    day_number,
                    summary,
                    key_patterns,
                    next_recommendation,
                ),
            )