from finforensic_layering_detector.layering import analyze

def test_detects_chain():
    rows = [{"from": "A", "to": "B", "amount": 100},
            {"from": "B", "to": "C", "amount": 99}]
    assert analyze(rows)["chains"][0]["path"] == ["A", "B", "C"]

def test_no_chain():
    rows = [{"from": "A", "to": "B", "amount": 100}]
    assert analyze(rows)["chains"] == []
