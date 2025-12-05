from .models import StudyFeatureRequest
from .client import call_ai

def build_prompt(req: StudyFeatureRequest) -> str:
    return f"""
You are an academic mentor at Lancaster University.

Create a short, practical weekly study plan in bullet points.

Programme: {req.programme}
Workload: {req.workload}
Mood: {req.mood}

Return ONLY the bullet points.
"""

def numbered_plan_formatter(text: str) -> str:
    """
    Clean AI text and convert into numbered weekly sections.
    Removes markdown and ensures consistent formatting.
    """
    # Clean markdown symbols
    cleaned = (
        text.replace("**", "")
            .replace("*", "")
            .replace("•", "-")
            .replace("\t", " ")
            .strip()
    )

    lines = [l.strip() for l in cleaned.split("\n") if l.strip()]
    formatted = []
    section_counter = 1

    for line in lines:
        # Detect a header (e.g. starts with a weekday or contains hours)
        if any(day in line.lower() for day in [
            "monday", "tuesday", "wednesday", "thursday",
            "friday", "saturday", "sunday"
        ]) and (":" in line or " – " in line or "(" in line):
            formatted.append(f"{section_counter}. {line}")
            section_counter += 1
        else:
            # Standard bullet
            formatted.append(f"- {line}")

    return "\n".join(formatted)


def generate_plan(req: StudyFeatureRequest):
    prompt = build_prompt(req)
    raw = call_ai(prompt)
    return numbered_plan_formatter(raw)


