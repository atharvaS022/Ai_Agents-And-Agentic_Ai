from config import MAX_HISTORY

def trim_history(messages):
    system = messages[0]
    recent = messages[1:]

    if len(recent)>MAX_HISTORY:
        recent = messages[-MAX_HISTORY:]

    return [system] + recent
