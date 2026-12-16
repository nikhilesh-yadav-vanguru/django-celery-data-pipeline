from pipeline.tasks import summarize

def test_summarize_cleans_and_aggregates():
    records = [
        {"id": 1, "amount": "100", "status": "Completed"},
        {"id": 1, "amount": "100", "status": "Completed"},
        {"id": 2, "amount": 50, "status": "pending"},
        {"id": 3, "amount": -10, "status": "pending"},
    ]
    result = summarize(records)
    assert result["total_records"] == 2
    assert result["total_amount"] == 150
    assert result["by_status"]["completed"] == 100
