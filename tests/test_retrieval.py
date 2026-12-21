from benford.retrieval import build_queries


def test_build_queries_ask_about_mad_when_mad_is_recommended():
    queries = build_queries("mad")
    assert len(queries) == 3
    assert "MAD" in queries[0]
    assert "MAD" in queries[1]
    assert "chi-square" not in " ".join(queries)


def test_build_queries_ask_about_chi_square_when_chi2_is_recommended():
    queries = build_queries("chi2")
    assert len(queries) == 3
    assert "chi-square" in queries[0]
    assert "chi-square" in queries[1]
    assert "MAD" not in " ".join(queries)
