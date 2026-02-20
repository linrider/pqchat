import json

def dumps(msg: dict) -> str:
    return json.dumps(msg, ensure_ascii = False)

def loads(raw: str) -> dict:
    result = json.loads(raw)
    
    if not isinstance(result, dict):
        raise ValueError("Message must be a JSON object")
    return result
