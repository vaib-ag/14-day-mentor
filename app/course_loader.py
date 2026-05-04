from lxml import etree
from pathlib import Path


class CourseLoader:
    def __init__(self, course_dir: str = "courses"):
        self.course_dir = Path(course_dir)

    def load_course(self, filename: str) -> dict:
        path = self.course_dir / filename

        if not path.exists():
            raise FileNotFoundError(f"Course file not found: {path}")

        tree = etree.parse(str(path))
        root = tree.getroot()

        course = {
            "id": root.get("id"),
            "version": root.get("version"),
            "metadata": self._parse_metadata(root),
            "mentor_personality": self._parse_mentor_personality(root),
            "safety_profile": self._parse_safety_profile(root),
            "lessons": self._parse_lessons(root),
        }

        return course

    def get_lesson_by_day(self, course: dict, day_number: int) -> dict:
        for lesson in course["lessons"]:
            if lesson["day"] == day_number:
                return lesson

        raise ValueError(f"No lesson found for day {day_number}")

    def _parse_metadata(self, root):
        metadata = root.find("metadata")
        if metadata is None:
            return {}

        return {
            child.tag: (child.text or "").strip()
            for child in metadata
        }

    def _parse_mentor_personality(self, root):
        node = root.find("mentor_personality")
        if node is None:
            return {}

        rules = []
        rules_node = node.find("rules")
        if rules_node is not None:
            rules = [(rule.text or "").strip() for rule in rules_node.findall("rule")]

        return {
            "mode": self._text(node, "mode"),
            "tone": self._text(node, "tone"),
            "rules": rules,
        }

    def _parse_safety_profile(self, root):
        node = root.find("safety_profile")
        if node is None:
            return {}

        keywords = []
        keywords_node = node.find("crisis_keywords")
        if keywords_node is not None:
            keywords = [
                (keyword.text or "").strip().lower()
                for keyword in keywords_node.findall("keyword")
            ]

        return {
            "not_medical_care": self._text(node, "not_medical_care"),
            "crisis_detection": self._text(node, "crisis_detection"),
            "escalation_required": self._text(node, "escalation_required"),
            "crisis_keywords": keywords,
            "crisis_response": self._text(node, "crisis_response"),
        }

    def _parse_lessons(self, root):
        lessons_node = root.find("lessons")
        if lessons_node is None:
            return []

        lessons = []

        for lesson in lessons_node.findall("lesson"):
            lessons.append({
                "day": int(lesson.get("day")),
                "id": lesson.get("id"),
                "title": self._text(lesson, "title"),
                "inspired_by": self._text(lesson, "inspired_by"),
                "theme": self._text(lesson, "theme"),
                "core_principle": self._text(lesson, "core_principle"),
                "explanation": self._text(lesson, "explanation"),
                "example": self._text(lesson, "example"),
                "exercise": self._text(lesson, "exercise"),
                "commitment_template": self._text(lesson, "commitment_template"),
                "reflection_questions": self._list_text(
                    lesson, "reflection_questions", "question"
                ),
                "evaluation_rules": self._evaluation_rules(lesson),
            })

        return lessons

    def _evaluation_rules(self, lesson):
        rules_node = lesson.find("evaluation_rules")
        if rules_node is None:
            return []

        rules = []
        for rule in rules_node.findall("rule"):
            rules.append({
                "type": rule.get("type"),
                "text": (rule.text or "").strip()
            })

        return rules

    def _list_text(self, parent, container_tag, item_tag):
        container = parent.find(container_tag)
        if container is None:
            return []

        return [
            (item.text or "").strip()
            for item in container.findall(item_tag)
        ]

    def _text(self, parent, tag):
        node = parent.find(tag)
        if node is None or node.text is None:
            return ""
        return node.text.strip()