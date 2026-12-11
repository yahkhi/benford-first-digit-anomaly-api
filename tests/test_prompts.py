from benford.models import KnowledgeChunk
from benford.prompts import build_prompt

RESULT = {"n": 1200, "p_value": 0.003, "mad": 0.011, "verdict_chi2": "nonconformity"}
NOTES = [
    KnowledgeChunk(
        source="04_choosing_chi2_or_mad.md", title="T", content="Note text 4"
    ),
]


def test_build_prompt_contains_result_and_notes():
    prompt = build_prompt(RESULT, NOTES)
    assert "- n: 1200" in prompt
    assert "04_choosing_chi2_or_mad.md" in prompt
    assert "Note text 4" in prompt
    assert "Write the answer in English" in prompt
