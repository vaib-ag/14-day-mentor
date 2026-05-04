class UserRepository:
    def __init__(self, db):
        self.db = db

    def get_or_create_user(
        self,
        telegram_user_id: int,
        telegram_chat_id: int,
        name: str | None = None,
        timezone: str = "Asia/Kolkata",
    ) -> dict:
        existing = self.get_by_telegram_user_id(telegram_user_id)

        if existing:
            return existing

        query = """
        INSERT INTO users (
            telegram_user_id,
            telegram_chat_id,
            name,
            timezone
        )
        VALUES (%s, %s, %s, %s)
        RETURNING *
        """

        with self.db.cursor() as cur:
            cur.execute(
                query,
                (
                    telegram_user_id,
                    telegram_chat_id,
                    name,
                    timezone,
                ),
            )
            return dict(cur.fetchone())

    def get_by_telegram_user_id(self, telegram_user_id: int) -> dict | None:
        query = """
        SELECT *
        FROM users
        WHERE telegram_user_id = %s
        """

        with self.db.cursor() as cur:
            cur.execute(query, (telegram_user_id,))
            row = cur.fetchone()

        return dict(row) if row else None