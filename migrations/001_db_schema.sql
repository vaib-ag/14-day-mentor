CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    telegram_user_id BIGINT UNIQUE NOT NULL,
    telegram_chat_id BIGINT NOT NULL,
    name TEXT,
    timezone TEXT DEFAULT 'Asia/Kolkata',
    preferred_reminder_time TIME DEFAULT '08:00',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    course_key TEXT UNIQUE NOT NULL,
    title TEXT NOT NULL,
    category TEXT,
    duration_days INT,
    xml_path TEXT NOT NULL,
    active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE user_course_enrollments (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    course_id INT REFERENCES courses(id),
    current_day INT DEFAULT 1,
    status TEXT DEFAULT 'active',
    started_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);

CREATE TABLE user_daily_sessions (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    enrollment_id INT REFERENCES user_course_enrollments(id),
    day_number INT NOT NULL,
    mood TEXT,
    energy_level TEXT,
    lesson_started_at TIMESTAMP DEFAULT NOW(),
    lesson_completed_at TIMESTAMP,
    status TEXT DEFAULT 'started'
);

CREATE TABLE user_responses (
    id SERIAL PRIMARY KEY,
    session_id INT REFERENCES user_daily_sessions(id),
    user_message TEXT NOT NULL,
    bot_feedback TEXT,
    score INT,
    classification TEXT,
    corrected_action TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE user_commitments (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    enrollment_id INT REFERENCES user_course_enrollments(id),
    day_number INT,
    commitment_text TEXT,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);

CREATE TABLE conversation_memory (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    memory_key TEXT,
    memory_value TEXT,
    importance INT DEFAULT 1,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);