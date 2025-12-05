from app.services import build_prompt
from app.models import StudyFeatureRequest

def test_build_prompt():
    req = StudyFeatureRequest(
        programme="MSc AI",
        workload="Two assignments",
        mood="tired"
    )
    result = build_prompt(req)
    assert "MSc AI" in result
    assert "Two assignments" in result
    assert "tired" in result
    assert "Lancaster University" in result
