from benford.explain import Explanation, explain
from benford.models import KnowledgeChunk

RESULT = {"n": 1200, "p_value": 0.003}
NOTES = [
    KnowledgeChunk(
        source="04_choosing_chi2_or_mad.md", title="T", content="Note text 4"
    ),
]


def test_explain_passes_prompt_to_generator():
    captured = {}

    def fake_generate(prompt: str) -> Explanation:
        captured["prompt"] = prompt
        return Explanation(
            summary="s",
            key_points=["k"],
            caveats=["c"],
            sources=[
                "Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law."
            ],
        )

    explanation = explain(RESULT, NOTES, generate=fake_generate)
    assert explanation.sources[0].startswith("Cerqueti")
    assert "RESULT:" in captured["prompt"]
    assert "Note text 4" in captured["prompt"]
