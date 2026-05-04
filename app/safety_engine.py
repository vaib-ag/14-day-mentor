class SafetyEngine:
    def __init__(self):
        self.default_crisis_keywords = [
            "suicide",
            "kill myself",
            "end my life",
            "self harm",
            "want to die",
            "can't go on",
            "cannot go on",
            "hurt myself",
        ]

    def detect_crisis(self, user_message: str, course_safety_profile: dict | None = None) -> bool:
        message = user_message.lower()

        keywords = self.default_crisis_keywords.copy()

        if course_safety_profile:
            keywords.extend(course_safety_profile.get("crisis_keywords", []))

        return any(keyword in message for keyword in keywords)

    def crisis_response(self) -> str:
        return (
            "I am really sorry you are feeling this. "
            "I cannot handle a crisis alone. Please contact local emergency services "
            "or a trusted person immediately. If you are in immediate danger, call "
            "emergency services now. If possible, move near another person and do not stay alone."
        )