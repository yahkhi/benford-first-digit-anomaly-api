from benford.retrieval import build_query


def test_build_query_contains_result_details():
    query = build_query(
        n=1200,
        verdict_chi2="nonconformity",
        verdict_mad="conformity",
        recommended_test="mad",
    )
    assert "1200" in query
    assert "Recommended test: mad" in query
    assert "disagree" in query


def test_build_query_no_disagreement_note_when_verdicts_match():
    query = build_query(
        n=300,
        verdict_chi2="conformity",
        verdict_mad="conformity",
        recommended_test="chi2",
    )
    assert "disagree" not in query
