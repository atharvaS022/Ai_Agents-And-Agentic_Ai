from memory import trim_history

def test_keeps_system_message():
    messages = [
        {"role":"system","content":"rules"},
        {"role":"user","content":"q1"},
        {"role":"assistant","content":"a1"},
    ]
    result = trim_history(messages)
    assert result[0]["role"] == "system"

def test_short_history_is_unchanged():
    messages = [
        {"role":"system","content":"rules"},
        {"role":"user","content":"q1"},
    ]
    result = trim_history(messages)
    assert result == messages

def test_old_messages_are_removed():
    messages = [{"role": "system", "content": "rules"}]
    for i in range(10):
        messages.append({"role": "user", "content": f"question {i}"})

    result = trim_history(messages)

    assert len(result) == 7
    assert result[0]["role"] == "system"
    assert result[-1]["content"] == "question 9"
    assert result[1]["content"] == "question 4"