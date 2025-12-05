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

def generate_plan(req: StudyFeatureRequest) -> str:
    prompt = build_prompt(req)
    return call_ai(prompt)
