CREATE TABLE IF NOT EXISTS conversation_messages (
    id SERIAL PRIMARY KEY,
    user_id INT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    telegram_chat_id BIGINT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('user', 'assistant', 'system')),
    message_text TEXT NOT NULL,
    course_key TEXT,
    lesson_day INT,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_conversation_messages_user_id
ON conversation_messages(user_id);

CREATE INDEX IF NOT EXISTS idx_conversation_messages_created_at
ON conversation_messages(created_at);


CREATE TABLE IF NOT EXISTS coaching_memory (
    id SERIAL PRIMARY KEY,
    user_id INT NOT NULL REFERENCES users(id) ON DELETE CASCADE,

    memory_key TEXT NOT NULL,
    memory_value TEXT NOT NULL,

    memory_type TEXT NOT NULL DEFAULT 'pattern',
    importance INT NOT NULL DEFAULT 3 CHECK (importance BETWEEN 1 AND 5),

    source TEXT DEFAULT 'ai_extracted',
    active BOOLEAN DEFAULT TRUE,

    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),

    UNIQUE(user_id, memory_key)
);

CREATE INDEX IF NOT EXISTS idx_coaching_memory_user_id
ON coaching_memory(user_id);

CREATE INDEX IF NOT EXISTS idx_coaching_memory_active
ON coaching_memory(active);

CREATE INDEX IF NOT EXISTS idx_coaching_memory_importance
ON coaching_memory(importance DESC);    


CREATE TABLE IF NOT EXISTS daily_memory_snapshots (
    id SERIAL PRIMARY KEY,
    user_id INT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    enrollment_id INT REFERENCES user_course_enrollments(id) ON DELETE SET NULL,
    day_number INT,
    summary TEXT NOT NULL,
    key_patterns TEXT,
    next_recommendation TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);