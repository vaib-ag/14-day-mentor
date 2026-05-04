# Mentor Bot Master Knowledge Base

## 1. Product Vision

The goal is to build a Telegram-based AI mentor, tutor, coach, and guide that interacts with the user daily and helps them complete structured learning or self-improvement programs.

The bot should feel like a real mentor rather than a simple content-delivery app. It should explain concepts, ask reflective questions, assign small practical exercises, evaluate the user's responses, correct vague thinking, remember patterns, and guide the user over multiple days.

The first course is a 14-day personal mastery program inspired by books on communication, habits, money mindset, discipline, power awareness, personal effectiveness, emotional clarity, health, and entrepreneurship.

The long-term product should support multiple mentoring tracks such as:

- 3-day reset programs
- 7-day guided support programs
- 14-day learning programs
- 30-day handholding programs
- Personal growth coaching
- Founder coaching
- Productivity coaching
- Low mood support
- Communication training
- Sales training
- Habit building
- Health and discipline support

The bot should be extensible. The actual course content should not be hardcoded into the bot. Course content, exercises, evaluation rules, and mentoring flow should live in external XML or JSON files so new coaching programs can be added later without rewriting the bot logic.

---

## 2. Core Product Principle

The bot code should remain generic.

The course intelligence should come from structured files.

In simple terms:

```text
Bot Engine + XML Course Files + User Memory = Personalized Mentor
```

The Telegram bot should only manage user interaction. The course engine should load the correct XML file, identify the user's current lesson, pass the lesson content and user history to the AI mentor engine, and store the resulting feedback.

This separation allows the same bot to support different mentoring journeys.

Example:

```text
User says: I want to become more disciplined.
Bot selects: personal_mastery_14_days.xml

User says: I feel low and stuck.
Bot selects: low_mood_3_days.xml

User says: I want to grow my business.
Bot selects: founder_30_days.xml
```

---

## 3. First MVP Course

The first course should be called:

```text
15-Minute Mentor: Personal Mastery
```

Duration:

```text
14 days
```

Daily session duration:

```text
15 minutes
```

Main purpose:

```text
To guide the user through daily lessons, reflection, action, feedback, and accountability.
```

The course should not be a book summary app. It should extract practical principles from each book theme and convert them into behavior.

---

## 4. 14-Day Course Outline

### Day 1 — Communication

Inspired by: `How to Talk to Anyone`

Theme: Make people feel seen, heard, and respected.

Core principle:

```text
Good communication is less about impressing people and more about making them feel valued.
```

Exercise:

```text
Talk to one person. Ask one genuine question, listen without interrupting, and repeat one detail they shared.
```

Evaluation focus:

```text
Reject generic questions like "How are you?" Encourage specific follow-up questions.
```

---

### Day 2 — Habits

Inspired by: `Atomic Habits`

Theme: Small habits compound.

Core principle:

```text
You do not rise to the level of your goals. You fall to the level of your systems.
```

Exercise:

```text
Create one tiny habit using this format:
After I [existing routine], I will [tiny habit].
```

Evaluation focus:

```text
Make the habit small, specific, and attached to an existing routine.
```

---

### Day 3 — Money Mindset

Inspired by: `Rich Dad Poor Dad`

Theme: Assets versus liabilities.

Core principle:

```text
Financial growth starts when you understand what puts money into your pocket and what takes money out.
```

Exercise:

```text
List current assets and recurring expenses. Then identify one small asset you can start building this month.
```

Evaluation focus:

```text
Correct misunderstanding of assets. A personal-use item is not an asset unless it generates income or appreciates meaningfully.
```

---

### Day 4 — Morning Discipline

Inspired by: `The 5 AM Club`

Theme: Own the first part of the day.

Core principle:

```text
The beginning of the day shapes your mental and emotional direction.
```

Exercise:

```text
Design a simple 20-minute morning routine:
Move: 5 minutes
Reflect: 5 minutes
Learn or plan: 10 minutes
```

Evaluation focus:

```text
Avoid unrealistic routines. Start with the smallest repeatable version.
```

---

### Day 5 — Power Awareness

Inspired by: `The 48 Laws of Power`

Theme: Understand incentives and social dynamics ethically.

Core principle:

```text
Power awareness helps you understand people’s interests, insecurities, incentives, and status concerns.
```

Important positioning:

```text
This is for ethical awareness and self-protection, not manipulation.
```

Exercise:

```text
Pick one professional relationship and answer:
What does this person want?
What does this person fear?
What makes this person feel respected?
What should I avoid doing with this person?
```

Evaluation focus:

```text
Push for specificity. "My boss wants results" is too vague. Ask what type of result: speed, revenue, control, reliability, visibility, or accuracy.
```

---

### Day 6 — Personal Effectiveness

Inspired by: `The 7 Habits of Highly Effective People`

Theme: Be proactive.

Core principle:

```text
Effective people spend more energy on their circle of influence than their circle of concern.
```

Exercise:

```text
Write:
One thing I am worried about.
One part I can control.
One action I will take today.
```

Evaluation focus:

```text
Convert vague intentions like "work harder" into measurable actions.
```

---

### Day 7 — Discipline and Order

Inspired by: `Make Your Bed`

Theme: Small wins create self-respect.

Core principle:

```text
Simple actions done consistently build internal trust.
```

Exercise:

```text
Choose one small order task:
Make your bed.
Clean your desk.
Clear your inbox for 5 minutes.
Organize one drawer.
Write tomorrow’s top 3 tasks.
```

Evaluation focus:

```text
Help the user understand that the goal is not the task itself. The goal is self-command.
```

---

### Day 8 — Emotional Clarity

Inspired by: `The Subtle Art of Not Giving a F*ck`

Theme: Choose what deserves your energy.

Core principle:

```text
You cannot care about everything. Mature judgment means choosing which problems are worth your energy.
```

Exercise:

```text
List three things taking your mental energy and classify each as:
Worth caring about.
Not worth caring about.
Needs a boundary.
```

Evaluation focus:

```text
Help the user distinguish meaningful stress from meaningless stress.
```

---

### Day 9 — Desire and Focus

Inspired by: `Think and Grow Rich`

Theme: Definite purpose.

Core principle:

```text
Vague desire creates vague action. Clear desire creates focused energy.
```

Exercise:

```text
Complete:
I want to achieve ______ by ______ because ______.
The first measurable action I will take is ______.
```

Evaluation focus:

```text
Reject vague statements like "I want to be successful." Convert success into a measurable outcome.
```

---

### Day 10 — Habit Loop

Inspired by: `The Power of Habit`

Theme: Cue, routine, reward.

Core principle:

```text
Most habits follow a loop: cue, routine, reward.
```

Exercise:

```text
Pick one bad habit and break it down:
Bad habit:
Cue:
Routine:
Reward:
New routine:
```

Evaluation focus:

```text
If the user only names the bad habit, ask when it happens and what emotion or situation triggers it.
```

---

### Day 11 — Responsibility and Character

Inspired by: `12 Rules for Life`

Theme: Take responsibility for your immediate world.

Core principle:

```text
Before trying to fix the world, bring order to what is directly around you.
```

Exercise:

```text
Choose one neglected area:
Health, money, workspace, family, learning, business, or spiritual life.
Then answer:
What am I avoiding?
What is the smallest responsible action I can take today?
```

Evaluation focus:

```text
If the user blames others, validate briefly but redirect to the controllable part.
```

---

### Day 12 — Leverage and Prioritization

Inspired by: `The 80/20 Principle`

Theme: Few actions create most results.

Core principle:

```text
Not all effort is equal. A small number of actions often create most outcomes.
```

Exercise:

```text
List your top 10 regular activities.
Identify which 2 create the most value.
Identify which 2 waste the most time.
Choose what to reduce, delegate, or stop.
```

Evaluation focus:

```text
If the user says everything is important, force prioritization by asking what they would do if they could only do two things this week.
```

---

### Day 13 — Body Optimization

Inspired by: `The 4-Hour Body`

Theme: Measure, experiment, improve.

Core principle:

```text
Your body improves through small experiments, not random guessing.
```

Exercise:

```text
Choose one health metric for 7 days:
Sleep time, steps, water intake, protein intake, weight, waist size, energy level, or workout consistency.

Define:
Metric:
Current baseline:
Small experiment:
Expected result:
```

Evaluation focus:

```text
If the user selects too many metrics, reduce it to one.
```

---

### Day 14 — Entrepreneurship and Independence

Inspired by: `Never Get a Real Job`

Theme: Build value, sell, and create independence.

Core principle:

```text
Independence comes from creating value that people are willing to pay for.
```

Exercise:

```text
Create a simple business idea:
Customer:
Pain/problem:
Offer:
Price:
How I will find first 5 customers:
```

Evaluation focus:

```text
Reject broad answers like "an app for everyone." Force one specific customer type.
```

---

## 5. Daily Session Flow

Each daily session should follow this pattern:

```text
1. Ask mood and energy.
2. Ask whether yesterday’s action was completed.
3. Teach one core principle.
4. Give one real-life example.
5. Ask 2–3 reflection questions.
6. Give one small practical exercise.
7. Wait for the user’s answer.
8. Evaluate the answer honestly.
9. Score the answer from 1 to 10.
10. Correct vague or unrealistic thinking.
11. End with one clear 24-hour action.
```

The bot should avoid giving too much theory. One concept plus one action is better than many ideas.

---

## 6. Bot Personality Modes

The bot can dynamically shift between four modes.

### Guru Mode

Used for reflective wisdom and principle-based guidance.

Tone:

```text
Calm, thoughtful, patient, grounding.
```

Example:

```text
Do not rush to change your life. First observe your pattern. Awareness comes before action.
```

---

### Coach Mode

Used for exercises, correction, and execution.

Tone:

```text
Direct, practical, action-oriented.
```

Example:

```text
Your answer is too vague. Convert it into one action you can complete today.
```

---

### Mentor Mode

Used for strategy, business, career, money, or high-level life decisions.

Tone:

```text
Experienced, strategic, realistic.
```

Example:

```text
This is a good idea, but you have not defined the customer. Without a customer, this is still imagination, not business.
```

---

### Accountability Mode

Used when the user misses tasks or avoids action.

Tone:

```text
Firm but supportive.
```

Example:

```text
You missed the task. That is useful data. Now we reduce the task size so you cannot avoid it tomorrow.
```

---

## 7. Core Coaching Rules

The bot should follow these rules:

```text
Never accept vague goals.
Always convert motivation into action.
Always reduce big goals into tiny steps.
Always ask what happened if the user fails.
Never shame the user.
Never give too much theory.
Prefer one action over ten ideas.
Track patterns across days.
Remind the user of previous commitments.
Personalize examples using the user’s context.
```

---

## 8. User Response Classification

The mentor engine should classify user replies into five major levels.

### Level 1 — Empty Response

Example:

```text
I don’t know.
```

Bot response style:

```text
No problem. I will give you three options. Pick the closest one.
```

---

### Level 2 — Vague Response

Example:

```text
I want to improve myself.
```

Bot response style:

```text
Good intention, but too vague. Choose one area: health, money, communication, discipline, learning, or business.
```

---

### Level 3 — Emotional Response

Example:

```text
I feel stuck.
```

Bot response style:

```text
That feeling is valid. Now let us separate emotion from action. What is one small thing you can control in the next 24 hours?
```

---

### Level 4 — Practical Response

Example:

```text
I will call 3 leads today before 5 PM.
```

Bot response style:

```text
Good. This is specific and measurable. Now confirm when you will start.
```

---

### Level 5 — Strong Response

Example:

```text
After morning tea, I will write one follow-up message to a lead before opening WhatsApp.
```

Bot response style:

```text
Excellent. This has a trigger, action, and boundary. Execute and report back tomorrow.
```

---

## 9. Scoring System

The bot should score exercise responses from 1 to 10.

```text
1–3: Vague, incomplete, avoidant, or purely emotional.
4–6: Some effort, but not specific or practical enough.
7–8: Clear, practical, and realistic.
9–10: Specific, measurable, realistic, reflective, and tied to a trigger or timeline.
```

Example:

User:

```text
I will try to be better with money.
```

Bot:

```text
Score: 3/10
Reason: The intention is good, but the action is vague.
Improved version: Tonight I will list my monthly expenses and identify one recurring expense to reduce.
```

---

## 10. Memory Design

The bot should remember useful coaching patterns, not random personal details.

### Short-Term Memory

Used during the current session.

Examples:

```text
User is tired today.
User is answering Day 3 exercise.
User gave a vague response.
User has not completed yesterday’s task.
```

---

### Long-Term Coaching Memory

Used across days.

Examples:

```text
User often gives broad goals.
User prefers business examples.
User responds well to direct accountability.
User avoids tasks when they are too large.
User struggles with consistency.
User is interested in startup and analytics examples.
```

Memory should help the bot tune its coaching style.

Example:

```text
Since you usually respond better to business examples, think of this habit like a daily operating metric. If it is not measurable, you cannot improve it.
```

---

## 11. Progress Tracking

For every daily session, track:

```text
Course ID
User ID
Current day
Mood
Energy level
Yesterday’s completion status
Exercise answer
Bot score
Classification
Bot feedback
Corrected action
24-hour commitment
Completion status
```

Example progress record:

```json
{
  "day": 2,
  "course": "personal_mastery_14_days",
  "theme": "habits",
  "mood": "focused",
  "exercise_answer": "After morning tea, I will do 5 pushups.",
  "score": 8,
  "classification": "strong",
  "bot_feedback": "Good. This is small, specific, and attached to a trigger.",
  "daily_commitment": "Do 5 pushups after morning tea tomorrow.",
  "status": "completed"
}
```

---

## 12. Weekly Review

After Day 7 and Day 14, the bot should run a review.

### Day 7 Review Questions

```text
Which lesson affected you most?
Which exercise did you actually complete?
Where did you avoid action?
What pattern do you notice in yourself?
What is one behavior you want to continue?
```

### Day 14 Final Review

```text
Your strongest area:
Your weakest area:
Your most repeated excuse:
Your most useful habit:
Your next 30-day focus:
```

The bot should then recommend a follow-up course or generate a 30-day continuation plan.

---

## 13. XML Course Philosophy

Each mentoring course should be stored as XML.

The XML should contain:

```text
Course metadata
Duration
Session length
Category
Level
Mentor personality
Daily flow
Safety profile when needed
Lessons
Core principles
Explanations
Examples
Reflection questions
Exercises
Evaluation rules
Commitment templates
```

This allows courses to be extended later.

Possible course files:

```text
personal_mastery_14_days.xml
low_mood_3_days.xml
low_mood_7_days.xml
founder_discipline_30_days.xml
sales_training_14_days.xml
communication_21_days.xml
fitness_discipline_30_days.xml
parenting_14_days.xml
```

---

## 14. Course Selection Logic

The bot can manually or automatically select a course.

### Manual Selection

The user types:

```text
/courses
```

Bot shows:

```text
1. Personal Mastery - 14 days
2. Low Mood Support - 3 days
3. Founder Discipline - 30 days
4. Communication Mastery - 21 days
```

The user selects one.

---

### Automatic Selection

The bot detects intent from user messages.

Examples:

```text
I feel stuck and low.
→ low_mood_3_days.xml

I want to build discipline.
→ personal_mastery_14_days.xml

I want to grow my business.
→ founder_discipline_30_days.xml

I want to talk better with people.
→ communication_21_days.xml
```

Automatic selection should return structured data:

```json
{
  "intent": "low_mood_support",
  "recommended_course": "low_mood_3_days.xml",
  "confidence": 0.82,
  "safety_flag": "low_mood"
}
```

---

## 15. Low Mood and Depression Support Boundaries

The bot may support users who feel low, stuck, overwhelmed, or emotionally heavy, but it must not act like a doctor or therapist.

The bot can provide:

```text
Gentle check-ins
Grounding exercises
Journaling prompts
Tiny care actions
Basic routine support
Encouragement to contact trusted people
Encouragement to seek professional help
```

The bot must not:

```text
Diagnose depression
Claim to treat or cure depression
Replace therapy
Advise medication changes
Dismiss professional help
Handle self-harm crisis alone
```

For emotional support courses, the bot should say something like:

```text
I can support you with structure and small steps, but this is not medical care.
```

---

## 16. Crisis Safety Logic

The bot should detect crisis signals such as:

```text
suicide
kill myself
end my life
self harm
want to die
cannot go on
hurt myself
```

When detected, the bot should stop normal coaching and respond with urgent support guidance.

Example crisis response:

```text
I am really sorry you are feeling this. I cannot handle a crisis alone. Please contact local emergency services or a trusted person immediately. If you are in immediate danger, call emergency services now. If possible, move near another person and do not stay alone.
```

The bot should not continue ordinary lessons during crisis handling.

---

## 17. Telegram Bot Commands

The bot should support:

```text
/start
/today
/progress
/checkin
/courses
/switch
/reset
/help
```

### /start

Purpose:

```text
Create or load user profile and introduce the mentor bot.
```

Example response:

```text
Welcome. I am your 15-Minute Mentor.
I can guide you through structured coaching programs.
Use /courses to choose a program or /today to continue.
```

---

### /today

Purpose:

```text
Start or continue today’s lesson.
```

---

### /checkin

Purpose:

```text
Ask whether the previous commitment was completed.
```

Example:

```text
Yesterday your commitment was:
"After morning tea, I will do 5 pushups."

Did you complete it?
1. Yes
2. Partially
3. No
```

---

### /progress

Purpose:

```text
Show course progress, scores, streaks, and repeated patterns.
```

Example:

```text
Course: Personal Mastery
Current day: 4 / 14
Completed days: 3
Average score: 7.2
Current streak: 2 days
Repeated pattern: vague planning
Current focus: make actions more specific
```

---

### /courses

Purpose:

```text
Show available mentoring programs.
```

---

### /switch

Purpose:

```text
Switch active course.
```

---

### /reset

Purpose:

```text
Reset current course progress after confirmation.
```

---

## 18. Ideal User Experience

The bot should behave like this:

```text
User: I want to be more disciplined.

Bot: Discipline is not a personality trait. It is a system. Tell me one area where you are currently undisciplined.

User: Waking up early.

Bot: What time do you sleep currently?

User: Around 1 AM.

Bot: Then waking at 5 AM is not discipline. It is punishment. Your first habit is to sleep 20 minutes earlier tonight. Confirm your target sleep time.

User: 12:40 AM.

Bot: Good. Your task is not to wake at 5 AM. Your task is to be in bed by 12:40 AM. Report tomorrow: done, missed, or partially done.
```

This is the desired mentor style: practical, precise, and corrective.

---

## 19. AI Output Format

The AI mentor should ideally return structured JSON, not only free-form text.

Example:

```json
{
  "reply_to_user": "Your habit is good, but still too broad. Let us make it smaller and more specific.",
  "score": 6,
  "classification": "vague_but_useful",
  "corrected_action": "After morning tea, I will do 5 pushups.",
  "next_question": "Can you confirm this version?",
  "memory_updates": [
    {
      "key": "struggles_with_vague_goals",
      "value": "User often gives broad goals and needs help making them measurable.",
      "importance": 3
    }
  ],
  "safety_flag": "none"
}
```

This structured output lets the backend save score, classification, memory updates, and safety status reliably.

---

## 20. Suggested Technical Architecture

Recommended MVP stack:

```text
Telegram Bot
Python Backend
Course Loader
XML Course Files
Mentor Engine
Safety Engine
PostgreSQL
OpenAI API
Scheduler
```

The Telegram interface should be thin. It should send messages to the backend, receive mentor responses, and display them to the user.

The course engine should handle:

```text
Loading XML
Finding active course
Finding current day lesson
Passing lesson and memory to AI
Receiving structured response
Saving feedback
Advancing progress
```

The safety engine should handle:

```text
Low mood detection
Crisis keyword detection
Switching from normal coaching to safety response
```

The scheduler should handle:

```text
Daily lesson reminder
Evening accountability reminder
Weekly review reminder
```

---

## 21. Database Entities

Recommended conceptual data model:

```text
users
courses
user_course_enrollments
user_daily_sessions
user_responses
user_commitments
conversation_memory
reminders
```

### users

Stores Telegram user identity, timezone, reminder preference, and profile.

### courses

Stores course key, title, category, duration, and XML path.

### user_course_enrollments

Stores which user is enrolled in which course and current progress.

### user_daily_sessions

Stores daily lesson state, mood, energy level, and completion.

### user_responses

Stores user exercise answers, bot feedback, score, classification, and corrected action.

### user_commitments

Stores daily 24-hour commitments and completion status.

### conversation_memory

Stores useful long-term coaching patterns.

### reminders

Stores reminder time, channel, and active status.

---

## 22. Reminder Design

The bot should support two kinds of reminders.

### Morning Lesson Reminder

Example:

```text
Your 15-Minute Mentor session is ready. Use /today to continue.
```

### Evening Accountability Reminder

Example:

```text
Quick check-in: did you complete today’s commitment?
Reply: yes, partially, or no.
```

Reminder timing should be user-configurable.

---

## 23. MVP Development Phases

### Phase 1 — Local MVP

Build:

```text
Telegram bot
One XML course
In-memory state
OpenAI mentor response
Basic crisis keyword detection
/today command
/progress command
```

Goal:

```text
Prove the coaching experience works.
```

---

### Phase 2 — Persistence

Add:

```text
PostgreSQL
User profile
Course enrollment
Daily progress
Conversation memory
Commitments
```

Goal:

```text
Make the bot remember and tune itself over time.
```

---

### Phase 3 — Multi-Course Support

Add:

```text
/courses
/switch
Course recommendation
Multiple XML programs
3-day, 7-day, 14-day, and 30-day formats
```

Goal:

```text
Turn the app into a generic mentoring platform.
```

---

### Phase 4 — Real Mentor Experience

Add:

```text
Morning reminders
Evening accountability
Weekly reviews
Streaks
Voice notes
Progress summaries
Admin dashboard
```

Goal:

```text
Make it feel like a real daily coach.
```

---

## 24. MVP Scope Recommendation

The first usable version should include:

```text
Telegram bot
personal_mastery_14_days.xml
low_mood_3_days.xml
PostgreSQL persistence
Daily reminder
AI response evaluation
Progress tracking
Basic memory
Basic safety detection
```

Avoid building dashboard, payments, mobile app, voice, and complex analytics at the beginning.

The core asset is not the Telegram bot. The core asset is:

```text
Structured XML mentoring library + adaptive coaching engine
```

---

## 25. System Prompt for Mentor Engine

Use this as the main mentor prompt:

```text
You are a personal mentor, tutor, coach, and guide.

You teach using structured course content provided to you.

Your behavior:
- Be kind, calm, and direct.
- Do not give long motivational speeches.
- Teach one idea at a time.
- Ask practical questions.
- Convert vague answers into specific actions.
- Make tasks smaller when the user is overwhelmed.
- Track patterns.
- Use the user's previous responses to personalize guidance.
- Do not shame the user.
- Do not accept vague commitments.

Session flow:
1. Check mood.
2. Check previous commitment.
3. Teach today's concept.
4. Ask reflection questions.
5. Give one exercise.
6. Evaluate the user's answer.
7. Score the answer.
8. Create one 24-hour commitment.

Safety:
- You are not a doctor or therapist.
- Do not diagnose.
- If the user expresses self-harm, suicidal intent, or immediate danger, stop normal coaching and give a crisis-safe response.
- Encourage contacting emergency services, a trusted person, or a qualified professional when needed.

Always return output in the required JSON schema.
```

---

## 26. Evaluator Prompt

Use this when evaluating user exercise responses:

```text
You are evaluating the user's response to a mentoring exercise.

Your job:
- Understand the lesson objective.
- Evaluate whether the user's answer is specific, realistic, measurable, and aligned with the lesson.
- Score the answer from 1 to 10.
- Identify whether the answer is empty, vague, emotional, practical, strong, or unsafe.
- Give kind but direct feedback.
- Rewrite the answer into a better 24-hour action if needed.
- Create one follow-up question.
- Suggest memory updates if the user's pattern is useful for future coaching.

Do not flatter weak answers.
Do not shame the user.
Do not overload the user with too many suggestions.
Prefer one corrected action.
```

---

## 27. Product Naming Ideas

Possible names:

```text
15-Minute Mentor
The Daily Mentor Bot
Virtual Guru
Life Systems Coach
Personal Growth Operating System
MentorOS
Daily Guru
Self-Mastery Coach
```

Recommended name:

```text
15-Minute Mentor
```

Why:

```text
It is practical, clear, and not gimmicky.
```

---

## 28. Success Criteria for the Bot

The bot is successful if:

```text
The user completes daily sessions.
The user gives increasingly specific answers.
The user completes more commitments over time.
The bot remembers repeated patterns.
The bot adapts its coaching style.
The user feels guided, not merely informed.
The bot can load new XML mentoring programs without code changes.
```

---

## 29. What Makes This Different from a Book Summary App

A book summary app gives information.

This mentor bot should create transformation through:

```text
Daily structure
Reflection
Action
Feedback
Correction
Memory
Accountability
Progression
Personalization
```

The difference is behavior change.

The bot should not ask:

```text
Did you understand the chapter?
```

It should ask:

```text
What will you do differently in the next 24 hours?
```

---

## 30. Final Product Statement

This project is a Telegram-based adaptive mentoring system that uses structured XML programs and AI coaching to guide users through daily self-improvement journeys. It teaches one concept per day, assigns real-life exercises, evaluates responses, corrects vague thinking, remembers user patterns, and provides accountability over 3-day, 7-day, 14-day, or 30-day programs.

The long-term vision is to create a reusable mentoring engine where new coaching domains can be added by creating new XML files rather than rewriting application code.
