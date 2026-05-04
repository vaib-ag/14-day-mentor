import json
import logging
import time
from google import genai
from google.genai import types

logger = logging.getLogger(__name__)


# For production, replace the loose JSON parsing with Structured Outputs 
# so the response reliably matches your schema.
# OpenAI’s documentation specifically recommends Structured Outputs when 
# you need model output to match a JSON Schema


from pydantic import BaseModel, Field

class MemoryUpdate(BaseModel):
    key: str
    value: str
    type: str = Field(description="preference|pattern|goal|struggle|commitment|course_progress|safety_note|coaching_style")
    importance: int

class EvaluationResponse(BaseModel):
    reply_to_user: str
    score: int
    classification: str = Field(description="empty|vague|emotional|practical|strong|unsafe")
    corrected_action: str
    next_question: str
    memory_updates: list[MemoryUpdate]
    safety_flag: str = Field(description="none|low_mood|crisis")

class MentorEngine:
    def __init__(self, api_keys: list[str], model_name: str = "gemma-4-31b-it"):
        self.api_keys = api_keys
        self.model_name = model_name
        self.current_key_index = 0
        self._setup_client()

    def _setup_client(self):
        key = self.api_keys[self.current_key_index]
        self.client = genai.Client(api_key=key)
        logger.info(f"Switched to Gemini API key index {self.current_key_index}")

    def _rotate_key(self):
        self.current_key_index = (self.current_key_index + 1) % len(self.api_keys)
        self._setup_client()

    def _call_gemini_with_retry(self, prompt: str, system_instruction: str = None) -> str:
        max_retries = len(self.api_keys) * 2
        for attempt in range(max_retries):
            try:
                config = types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    thinking_config=types.ThinkingConfig(thinking_level="high"),
                    response_mime_type="application/json",
                    response_schema=EvaluationResponse,
                )
                
                response = self.client.models.generate_content(
                    model=self.model_name,
                    contents=prompt,
                    config=config
                )
                
                return response.text
            except Exception as e:
                logger.error(f"Error calling Gemini/Gemma: {e}")
                
                if "429" in str(e) or "ResourceExhausted" in str(e) or "quota" in str(e).lower() or attempt < max_retries - 1:
                    logger.warning(f"Rotating key due to error...")
                    self._rotate_key()
                    time.sleep(1) # Small delay
                    continue
                raise e
        raise Exception("All API keys exhausted or failing.")

    def build_lesson_intro(
        self,
        lesson: dict,
        memory_context_text: str = "",
    ) -> str:
        memory_section = ""

        if memory_context_text:
            memory_section = f"""

I remember these useful coaching notes about you:
{memory_context_text}
"""

        return f"""
📖 *Today’s lesson:* {lesson["title"]}

💡 *Core principle:*
{lesson["core_principle"]}

📝 *Explanation:*
{lesson["explanation"]}

✨ *Example:*
{lesson["example"]}

🤔 *Reflection questions:*
{self._format_list(lesson["reflection_questions"])}

🚀 *Exercise:*
{lesson["exercise"]}

*Before we go ahead, tell me your current mood and energy level.* 🌈
{memory_section}
""".strip()

    def evaluate_user_response(
        self,
        lesson: dict,
        user_message: str,
        memory_context_text: str = "",
    ) -> dict:
        system_prompt = """
You are a personal mentor and coach.

Evaluate the user's response to the lesson exercise.

You must use memory carefully:
- Use memory only to personalize guidance.
- Do not mention memory in a creepy way.
- Do not overfit based on one past mistake.
- If the user has a known pattern, gently coach around it.

Rules:
- Be kind, warm, and direct.
- Use emojis naturally to make the conversation feel friendly and engaging (but don't overdo it).
- Do not accept vague answers.
- Convert vague answers into specific actions.
- If the answer is too ambitious, make it smaller.
- Score the answer from 1 to 10.
- Create one corrected 24-hour action.
- Suggest memory updates only when the insight is useful for future coaching.
- Do not save trivial facts.
- Do not save sensitive personal information unless clearly relevant to safety or coaching.
"""

        payload = {
            "lesson": lesson,
            "user_message": user_message,
            "memory_context": memory_context_text,
        }

        try:
            text = self._call_gemini_with_retry(
                prompt=json.dumps(payload),
                system_instruction=system_prompt
            )
            
            return json.loads(text)
        except Exception as e:
            logger.error(f"Failed to evaluate user response: {e}")
            return {
                "reply_to_user": "I'm having trouble processing that right now. Let's try again.",
                "score": 0,
                "classification": "error",
                "corrected_action": "",
                "next_question": "Could you please rephrase or try again?",
                "memory_updates": [],
                "safety_flag": "none",
            }

    def _format_list(self, items):
        if not items:
            return ""
        return "\n".join([f"- {item}" for item in items])