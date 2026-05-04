# Mentor Bot Memory & Database Schema Guide

This document explains how the memory system and database schema work for the Telegram-based AI mentor bot.

The goal is to help a coding agent understand:

- What tables exist
- What each table is used for
- How memory flows through the bot
- How long-term coaching memory differs from raw conversation history
- How XML course content connects with user progress and memory
- How to safely extend the system later

---

## 1. High-Level System Purpose

The mentor bot is a Telegram-based coaching system that guides a user through structured programs such as:

- 14-day personal mastery course
- 3-day low mood support
- 7-day emotional reset
- 30-day founder discipline course
- Communication training
- Habit-building programs

Course content lives outside the codebase in XML files. The bot loads the correct XML course, teaches the current lesson, asks the user to complete exercises, evaluates the response using AI, and stores useful memory for future personalization.

The memory system exists so the bot can behave like a real mentor, not a stateless chatbot.

Example:

```text
Day 1: User gives vague goals.
Bot stores: User often needs help converting broad intentions into measurable actions.

Day 2: Bot uses that memory and says:
"Since you tend to think in broad goals, today we will make your habit very specific."
```

---

## 2. Memory Design Philosophy

There are two different forms of memory.

### 2.1 Conversation History

This is the raw message log.

It stores what the user and bot said.

Example:

```text
User: I want to be more disciplined.
Assistant: Good. Where do you currently lose discipline?
```

This is useful for:

- Debugging
- Recent context
- Reviewing previous conversations
- Building summaries
- Understanding the last few user interactions

Conversation history should not be treated as long-term personality memory.

---

### 2.2 Coaching Memory

This is distilled long-term memory.

It stores useful patterns, preferences, goals, struggles, and coaching notes.

Example:

```text
memory_key: pattern_vague_goals
memory_value: User often gives broad goals and needs help converting them into measurable actions.
memory_type: pattern
importance: 5
```

This is useful for:

- Personalizing future lessons
- Adapting coaching tone
- Tracking repeated user patterns
- Remembering long-term goals
- Avoiding repetitive generic advice

Only durable and useful insights should be stored here.

---

## 3. What Should Be Stored as Memory

Good memory examples:

```text
User prefers business/startup examples.
User struggles with vague goals.
User wants to build better discipline.
User often avoids tasks when they feel too large.
User responds well to direct accountability.
User is currently working on a 14-day personal mastery course.
```

Bad memory examples:

```text
User said hello.
User drank tea today.
User was tired at 8:12 PM.
User typed "ok".
User completed a single tiny task once.
```

Store memory only if it will improve future coaching.

---

## 4. Memory Types

The system supports these memory types:

| Memory Type | Purpose |
|---|---|
| `preference` | User preferences for tone, examples, format, language, coaching style |
| `pattern` | Repeated user behavior or thinking pattern |
| `goal` | Long-term or medium-term goal |
| `struggle` | Recurring difficulty or blocker |
| `commitment` | Important action the user has committed to |
| `course_progress` | Current course state or learning direction |
| `safety_note` | Safety-relevant coaching note, especially emotional support or crisis detection |
| `coaching_style` | How the bot should guide this user |

---

## 5. Recommended Project Structure

```text
mentor-bot/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── telegram_bot.py
│   ├── course_loader.py
│   ├── mentor_engine.py
│   ├── safety_engine.py
│   ├── db.py
│   ├── user_repository.py
│   ├── memory_repository.py
│   ├── memory_service.py
│   └── scheduler.py
│
├── courses/
│   ├── personal_mastery_14_days.xml
│   ├── low_mood_3_days.xml
│   └── founder_30_days.xml
│
├── migrations/
│   ├── 001_init.sql
│   └── 002_memory.sql
│
├── prompts/
│   ├── system_mentor_prompt.txt
│   └── evaluator_prompt.txt
│
├── requirements.txt
├── .env
└── README.md
```

For the MVP, keep memory files directly in the `app/` folder:

```text
app/memory_repository.py
app/memory_service.py
```

Later, if the system grows, memory can become its own package:

```text
app/memory/
├── repository.py
├── service.py
├── extractor.py
└── summarizer.py
```

---

# 6. Complete Database Schema

The following schema is designed for PostgreSQL.

---

## 6.1 `users`

Stores Telegram users who interact with the mentor bot.

```sql
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    telegram_user_id BIGINT UNIQUE NOT NULL,
    telegram_chat_id BIGINT NOT NULL,
    name TEXT,
    timezone TEXT DEFAULT 'Asia/Kolkata',
    preferred_reminder_time TIME DEFAULT '08:00',
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Internal database user ID |
| `telegram_user_id` | BIGINT UNIQUE | Telegram user ID from Telegram API |
| `telegram_chat_id` | BIGINT | Telegram chat ID used to send messages/reminders |
| `name` | TEXT | User's Telegram display name |
| `timezone` | TEXT | User timezone for reminders and scheduling |
| `preferred_reminder_time` | TIME | Daily reminder time |
| `created_at` | TIMESTAMP | When user was created |

### Usage

Use this table whenever a Telegram user starts the bot.

The bot should call:

```python
get_or_create_user(telegram_user_id, telegram_chat_id, name, timezone)
```

before saving progress, messages, or memory.

---

## 6.2 `courses`

Stores metadata about available XML-based courses.

```sql
CREATE TABLE IF NOT EXISTS courses (
    id SERIAL PRIMARY KEY,
    course_key TEXT UNIQUE NOT NULL,
    title TEXT NOT NULL,
    category TEXT,
    duration_days INT,
    xml_path TEXT NOT NULL,
    active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Internal course ID |
| `course_key` | TEXT UNIQUE | Stable identifier, usually matching XML course ID |
| `title` | TEXT | Human-readable course name |
| `category` | TEXT | Course category such as `personal_growth`, `emotional_support`, `business` |
| `duration_days` | INT | Number of course days |
| `xml_path` | TEXT | Path to the XML file |
| `active` | BOOLEAN | Whether the course is available |
| `created_at` | TIMESTAMP | When course was registered |

### Example Rows

```text
course_key: personal_mastery_14_days
xml_path: courses/personal_mastery_14_days.xml

course_key: low_mood_3_days
xml_path: courses/low_mood_3_days.xml
```

---

## 6.3 `user_course_enrollments`

Tracks which course a user is currently taking.

```sql
CREATE TABLE IF NOT EXISTS user_course_enrollments (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    course_id INT REFERENCES courses(id) ON DELETE CASCADE,
    current_day INT DEFAULT 1,
    status TEXT DEFAULT 'active',
    started_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Internal enrollment ID |
| `user_id` | INT | User taking the course |
| `course_id` | INT | Course being taken |
| `current_day` | INT | Current lesson day |
| `status` | TEXT | `active`, `paused`, `completed`, `cancelled` |
| `started_at` | TIMESTAMP | Course start time |
| `completed_at` | TIMESTAMP | Course completion time |

### Usage

The bot uses this table to know:

```text
Which course is active?
Which day should be taught today?
Has the course been completed?
```

---

## 6.4 `user_daily_sessions`

Tracks one lesson session for one user on one day.

```sql
CREATE TABLE IF NOT EXISTS user_daily_sessions (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    enrollment_id INT REFERENCES user_course_enrollments(id) ON DELETE CASCADE,
    day_number INT NOT NULL,
    mood TEXT,
    energy_level TEXT,
    lesson_started_at TIMESTAMP DEFAULT NOW(),
    lesson_completed_at TIMESTAMP,
    status TEXT DEFAULT 'started'
);
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Session ID |
| `user_id` | INT | User who started the session |
| `enrollment_id` | INT | Course enrollment this session belongs to |
| `day_number` | INT | Course day number |
| `mood` | TEXT | User's mood at session start |
| `energy_level` | TEXT | User's energy level |
| `lesson_started_at` | TIMESTAMP | When lesson started |
| `lesson_completed_at` | TIMESTAMP | When lesson was completed |
| `status` | TEXT | `started`, `awaiting_response`, `completed`, `skipped` |

### Usage

This table supports daily tracking and analytics.

Example:

```text
Day 4 lesson started
User mood: tired
Energy: low
Status: awaiting_response
```

---

## 6.5 `user_responses`

Stores user exercise responses and AI feedback.

```sql
CREATE TABLE IF NOT EXISTS user_responses (
    id SERIAL PRIMARY KEY,
    session_id INT REFERENCES user_daily_sessions(id) ON DELETE CASCADE,
    user_message TEXT NOT NULL,
    bot_feedback TEXT,
    score INT,
    classification TEXT,
    corrected_action TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Response ID |
| `session_id` | INT | Daily session this response belongs to |
| `user_message` | TEXT | User's exercise answer |
| `bot_feedback` | TEXT | AI-generated coaching feedback |
| `score` | INT | Score from 1 to 10 |
| `classification` | TEXT | `empty`, `vague`, `emotional`, `practical`, `strong`, `unsafe` |
| `corrected_action` | TEXT | Bot's improved version of user's action |
| `created_at` | TIMESTAMP | Response timestamp |

### Usage

This table stores structured coaching evaluations.

Example:

```text
User: I will exercise daily.
Score: 4
Classification: vague
Corrected action: After morning tea, I will do 5 pushups.
```

---

## 6.6 `user_commitments`

Stores 24-hour user commitments created at the end of each lesson.

```sql
CREATE TABLE IF NOT EXISTS user_commitments (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    enrollment_id INT REFERENCES user_course_enrollments(id) ON DELETE CASCADE,
    day_number INT,
    commitment_text TEXT,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Commitment ID |
| `user_id` | INT | User who made the commitment |
| `enrollment_id` | INT | Related course enrollment |
| `day_number` | INT | Course day related to the commitment |
| `commitment_text` | TEXT | Action the user agreed to do |
| `status` | TEXT | `pending`, `completed`, `partial`, `missed` |
| `created_at` | TIMESTAMP | When commitment was created |
| `completed_at` | TIMESTAMP | When user reported completion |

### Usage

At the start of the next day, the bot checks yesterday's commitment.

Example:

```text
Yesterday your commitment was:
"After brushing my teeth, I will meditate for one minute."

Did you complete it?
```

---

## 6.7 `conversation_messages`

Stores raw user and assistant messages.

```sql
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
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Message ID |
| `user_id` | INT | Internal user ID |
| `telegram_chat_id` | BIGINT | Telegram chat where message occurred |
| `role` | TEXT | `user`, `assistant`, or `system` |
| `message_text` | TEXT | Raw message text |
| `course_key` | TEXT | Course context when message was sent |
| `lesson_day` | INT | Lesson day context |
| `created_at` | TIMESTAMP | Message timestamp |

### Usage

Use this table for recent context.

The bot should usually fetch the last 6 to 10 messages and pass them to the AI as short-term context.

Do not pass hundreds of messages to the AI every time.

---

## 6.8 `coaching_memory`

Stores distilled long-term coaching memory.

```sql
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
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Memory ID |
| `user_id` | INT | User this memory belongs to |
| `memory_key` | TEXT | Stable key such as `pattern_vague_goals` |
| `memory_value` | TEXT | Actual memory content |
| `memory_type` | TEXT | Type such as `preference`, `pattern`, `goal`, `struggle` |
| `importance` | INT | 1 to 5 importance rating |
| `source` | TEXT | `ai_extracted`, `user_manual`, `safety_engine`, etc. |
| `active` | BOOLEAN | If false, memory is ignored without deleting history |
| `created_at` | TIMESTAMP | When memory was first created |
| `updated_at` | TIMESTAMP | When memory was last updated |

### Usage

This is the most important memory table.

The AI can suggest memory updates after evaluating a response.

Example AI output:

```json
{
  "memory_updates": [
    {
      "key": "pattern_vague_goals",
      "value": "User often gives broad goals and needs help converting them into measurable actions.",
      "type": "pattern",
      "importance": 5
    }
  ]
}
```

The app should then save or update this memory in `coaching_memory`.

---

## 6.9 `daily_memory_snapshots`

Stores summaries of a user's day or lesson session.

```sql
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
```

### Column Explanation

| Column | Type | Purpose |
|---|---|---|
| `id` | SERIAL PRIMARY KEY | Snapshot ID |
| `user_id` | INT | User this snapshot belongs to |
| `enrollment_id` | INT | Related course enrollment |
| `day_number` | INT | Course day number |
| `summary` | TEXT | Daily summary |
| `key_patterns` | TEXT | Noted patterns from the day |
| `next_recommendation` | TEXT | Suggestion for next session |
| `created_at` | TIMESTAMP | Snapshot creation time |

### Usage

Use this after a lesson is completed.

Example:

```text
summary: User completed Day 2 habit lesson and created a habit stack.
key_patterns: User initially gave a vague habit but improved after prompting.
next_recommendation: Continue making commitments specific and tiny.
```

---

# 7. Recommended Full Migration File

Use this as a full initial migration if starting fresh.

```sql
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    telegram_user_id BIGINT UNIQUE NOT NULL,
    telegram_chat_id BIGINT NOT NULL,
    name TEXT,
    timezone TEXT DEFAULT 'Asia/Kolkata',
    preferred_reminder_time TIME DEFAULT '08:00',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS courses (
    id SERIAL PRIMARY KEY,
    course_key TEXT UNIQUE NOT NULL,
    title TEXT NOT NULL,
    category TEXT,
    duration_days INT,
    xml_path TEXT NOT NULL,
    active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS user_course_enrollments (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    course_id INT REFERENCES courses(id) ON DELETE CASCADE,
    current_day INT DEFAULT 1,
    status TEXT DEFAULT 'active',
    started_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS user_daily_sessions (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    enrollment_id INT REFERENCES user_course_enrollments(id) ON DELETE CASCADE,
    day_number INT NOT NULL,
    mood TEXT,
    energy_level TEXT,
    lesson_started_at TIMESTAMP DEFAULT NOW(),
    lesson_completed_at TIMESTAMP,
    status TEXT DEFAULT 'started'
);

CREATE TABLE IF NOT EXISTS user_responses (
    id SERIAL PRIMARY KEY,
    session_id INT REFERENCES user_daily_sessions(id) ON DELETE CASCADE,
    user_message TEXT NOT NULL,
    bot_feedback TEXT,
    score INT,
    classification TEXT,
    corrected_action TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS user_commitments (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE CASCADE,
    enrollment_id INT REFERENCES user_course_enrollments(id) ON DELETE CASCADE,
    day_number INT,
    commitment_text TEXT,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);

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

CREATE INDEX IF NOT EXISTS idx_conversation_messages_user_id
ON conversation_messages(user_id);

CREATE INDEX IF NOT EXISTS idx_conversation_messages_created_at
ON conversation_messages(created_at);

CREATE INDEX IF NOT EXISTS idx_coaching_memory_user_id
ON coaching_memory(user_id);

CREATE INDEX IF NOT EXISTS idx_coaching_memory_active
ON coaching_memory(active);

CREATE INDEX IF NOT EXISTS idx_coaching_memory_importance
ON coaching_memory(importance DESC);
```

---

# 8. Runtime Memory Flow

## Step 1: User Sends Message

Example:

```text
User: I want to build discipline but I keep failing.
```

The bot stores this in `conversation_messages`:

```text
role: user
message_text: I want to build discipline but I keep failing.
course_key: personal_mastery_14_days
lesson_day: 2
```

---

## Step 2: Bot Fetches Relevant Memory

Before calling AI, the bot loads:

```text
Recent messages from conversation_messages
Important active memories from coaching_memory
```

Example memory context sent to AI:

```text
Long-term coaching memory:
- [goal, importance 4] goal_build_discipline: User wants to build better personal discipline.
- [pattern, importance 5] pattern_vague_goals: User often gives broad goals and needs help making them measurable.

Recent conversation:
- user: I want to build discipline but I keep failing.
```

---

## Step 3: AI Responds with Feedback and Memory Updates

Example AI output:

```json
{
  "reply_to_user": "You are describing a pattern, not a failure. We need to make the task smaller.",
  "score": 5,
  "classification": "emotional",
  "corrected_action": "After morning tea, I will do 5 pushups.",
  "next_question": "Can you confirm this version?",
  "memory_updates": [
    {
      "key": "struggle_consistency",
      "value": "User struggles with consistency and may need smaller, easier commitments.",
      "type": "struggle",
      "importance": 4
    }
  ],
  "safety_flag": "none"
}
```

---

## Step 4: App Saves Memory Updates

The app inserts or updates records in `coaching_memory`.

If the same `memory_key` already exists for the user, it updates the existing row.

This prevents duplicates.

---

## Step 5: Bot Saves Its Reply

The bot stores its own message in `conversation_messages`:

```text
role: assistant
message_text: You are describing a pattern, not a failure...
```

---

# 9. Important Repository Responsibilities

## 9.1 `UserRepository`

Responsible for:

```text
Creating users
Finding users by Telegram ID
Returning internal user ID
```

Important method:

```python
get_or_create_user(telegram_user_id, telegram_chat_id, name, timezone)
```

---

## 9.2 `MemoryRepository`

Responsible for direct database operations.

Important methods:

```python
save_message(...)
upsert_memory(...)
bulk_upsert_memory(...)
get_relevant_memory(...)
get_recent_messages(...)
deactivate_memory(...)
save_daily_snapshot(...)
```

This layer should not contain AI logic.

---

## 9.3 `MemoryService`

Responsible for business logic around memory.

Important methods:

```python
record_user_message(...)
record_bot_message(...)
apply_ai_memory_updates(...)
get_context_for_ai(...)
format_memory_for_prompt(...)
```

This layer decides:

```text
Which memory to send to AI
How to format memory
Which AI memory updates are worth saving
How to normalize memory keys
```

---

# 10. Telegram Commands Related to Memory

## `/memory`

Shows active coaching memory.

Example response:

```text
Current coaching memory:

- pattern_vague_goals (pattern, importance 5): User often gives broad goals and needs help converting them into measurable actions.
- prefers_business_examples (preference, importance 4): User understands concepts better through startup and business examples.
```

---

## `/remember`

Manually stores memory.

Example:

```text
/remember prefers_direct_coaching I respond better to direct accountability.
```

This creates:

```text
memory_key: prefers_direct_coaching
memory_value: I respond better to direct accountability.
memory_type: preference
importance: 4
source: user_manual
```

---

## `/forget`

Deactivates a memory key.

Example:

```text
/forget pattern_vague_goals
```

This does not delete the row. It sets:

```text
active = FALSE
```

This is better than deleting because it preserves audit/history.

---

# 11. Memory Safety Rules

The memory system must avoid storing overly sensitive or unnecessary information.

## 11.1 Store Carefully

The bot may store:

```text
User prefers short answers.
User wants to build discipline.
User struggles with vague goals.
User is currently doing a low mood support course.
```

## 11.2 Avoid Storing

The bot should not store:

```text
Highly sensitive personal details unless directly needed for safety
Random daily events
One-time emotional reactions
Private details unrelated to coaching
Temporary mood unless part of a repeated pattern
```

## 11.3 Safety Notes

If crisis language is detected, store only a minimal safety note.

Example:

```text
memory_key: safety_crisis_language_detected
memory_value: User message triggered crisis-language detection. Future responses should prioritize safety and supportive escalation.
memory_type: safety_note
importance: 5
source: safety_engine
```

Do not store graphic details.

---

# 12. Memory Prompt Format

When sending memory to AI, format it like this:

```text
Long-term coaching memory:
- [preference, importance 4] prefers_business_examples: User understands lessons better when explained through business/startup examples.
- [pattern, importance 5] pattern_vague_goals: User often gives broad goals and needs help converting them into measurable actions.

Recent conversation:
- user: I want to be more disciplined.
- assistant: Good. Which area of discipline is currently weak?
```

The AI should use this to personalize guidance without sounding creepy.

Bad response:

```text
I remember that you are a person who struggles with vague goals.
```

Better response:

```text
Let's make this specific so it becomes actionable.
```

---

# 13. AI Output Contract for Memory

The AI evaluator should return JSON like this:

```json
{
  "reply_to_user": "Your answer is a good start, but it is still too broad.",
  "score": 6,
  "classification": "vague",
  "corrected_action": "After morning tea, I will write my top 1 priority for the day.",
  "next_question": "Can you confirm this corrected version?",
  "memory_updates": [
    {
      "key": "pattern_vague_goals",
      "value": "User often gives broad goals and benefits from converting them into measurable actions.",
      "type": "pattern",
      "importance": 5
    }
  ],
  "safety_flag": "none"
}
```

The app should parse `memory_updates` and save them through `MemoryService.apply_ai_memory_updates()`.

---

# 14. Course XML and Memory Interaction

XML course files provide the lesson content.

Database memory personalizes how the lesson is delivered.

Example:

```xml
<lesson day="2" id="habits_01">
    <title>Small Habits Compound</title>
    <theme>habits</theme>
    <exercise>
        Create one tiny habit using this format:
        After I [existing routine], I will [tiny new habit].
    </exercise>
</lesson>
```

Memory might contain:

```text
User often creates unrealistic routines.
```

So the bot says:

```text
Today, don't choose a big routine. Your habit must take less than 2 minutes.
```

---

# 15. Common Queries

## Get or create user

```sql
SELECT * FROM users WHERE telegram_user_id = $1;
```

If not found:

```sql
INSERT INTO users (telegram_user_id, telegram_chat_id, name, timezone)
VALUES ($1, $2, $3, $4)
RETURNING *;
```

---

## Get active memory

```sql
SELECT memory_key, memory_value, memory_type, importance, updated_at
FROM coaching_memory
WHERE user_id = $1
  AND active = TRUE
ORDER BY importance DESC, updated_at DESC
LIMIT 10;
```

---

## Get recent messages

```sql
SELECT role, message_text, course_key, lesson_day, created_at
FROM conversation_messages
WHERE user_id = $1
ORDER BY created_at DESC
LIMIT 10;
```

Reverse rows in application code before sending to AI so the oldest recent message appears first.

---

## Upsert memory

```sql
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
VALUES ($1, $2, $3, $4, $5, $6, TRUE, NOW())
ON CONFLICT (user_id, memory_key)
DO UPDATE SET
    memory_value = EXCLUDED.memory_value,
    memory_type = EXCLUDED.memory_type,
    importance = GREATEST(coaching_memory.importance, EXCLUDED.importance),
    source = EXCLUDED.source,
    active = TRUE,
    updated_at = NOW();
```

---

## Forget memory

```sql
UPDATE coaching_memory
SET active = FALSE,
    updated_at = NOW()
WHERE user_id = $1
  AND memory_key = $2;
```

---

# 16. Example End-to-End Memory Scenario

## Day 1

User says:

```text
I want to improve my life.
```

AI evaluates:

```text
This is too vague.
```

Memory saved:

```text
memory_key: pattern_vague_goals
memory_value: User often gives broad goals and needs help converting them into measurable actions.
memory_type: pattern
importance: 5
```

---

## Day 2

User starts habit lesson.

Memory context includes:

```text
pattern_vague_goals: User often gives broad goals and needs measurable action framing.
```

Bot says:

```text
Today we will make the habit very specific. It must have a trigger, a tiny action, and a clear time.
```

User says:

```text
After tea, I will do 5 pushups.
```

AI evaluates:

```text
Good. This is clear and small.
```

Memory updated:

```text
memory_key: responds_to_tiny_habits
memory_value: User improves commitment quality when actions are made tiny and attached to an existing routine.
memory_type: pattern
importance: 4
```

---

# 17. Future Extensions

Later, the memory system can be extended with:

```text
Vector embeddings for semantic memory retrieval
Weekly memory summaries
Automatic stale memory expiry
Memory confidence score
User-editable memory dashboard
Mood trend analysis
Course recommendation based on memory
Separate emotional support safety profile
```

For MVP, avoid vector memory. Start with relational memory using `coaching_memory` and `conversation_messages`.

---

# 18. Coding Agent Implementation Checklist

Use this checklist when implementing memory.

```text
1. Create users table.
2. Create courses table.
3. Create user_course_enrollments table.
4. Create user_daily_sessions table.
5. Create user_responses table.
6. Create user_commitments table.
7. Create conversation_messages table.
8. Create coaching_memory table.
9. Create daily_memory_snapshots table.
10. Add UserRepository.
11. Add MemoryRepository.
12. Add MemoryService.
13. Update Telegram bot to call get_or_create_user before handling messages.
14. Save every user message to conversation_messages.
15. Save every bot reply to conversation_messages.
16. Fetch relevant coaching_memory before AI calls.
17. Fetch recent conversation_messages before AI calls.
18. Format memory into prompt context.
19. Parse AI memory_updates.
20. Upsert memory updates into coaching_memory.
21. Add /memory command.
22. Add /remember command.
23. Add /forget command.
24. Add safety memory note when crisis language is detected.
25. Test memory with manual commands first.
26. Test memory generated by AI second.
```

---

# 19. Recommended MVP Rule

Do not overbuild memory initially.

Start with:

```text
conversation_messages
coaching_memory
/memory
/remember
/forget
```

Then add:

```text
user_daily_sessions
user_responses
user_commitments
```

Then add:

```text
daily_memory_snapshots
weekly review
automatic course recommendation
```

The first goal is simple:

> The bot should remember useful coaching patterns and use them in the next lesson.

---

# 20. Final Summary

The memory system has one job:

> Help the mentor bot become more personalized over time without becoming noisy, invasive, or unsafe.

Use raw conversation history for short-term context.

Use coaching memory for long-term mentor intelligence.

Use XML for course content.

Use PostgreSQL for user progress, messages, commitments, and memory.

The bot should feel like it remembers the user's learning journey, not like it is storing random facts.
