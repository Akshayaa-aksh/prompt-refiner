import json
import re

def extract_json(text):
    try:
        json_match = re.search(r'\{.*\}', text, re.DOTALL)
        if json_match:
            return json_match.group()
        return None
    except:
        return None


def validate_output(output):
    try:
        json_text = extract_json(output)

        if not json_text:
            return False, None

        data = json.loads(json_text)

        required_keys = ["intent", "cleaned_query", "entities", "missing_info", "confidence"]

        for key in required_keys:
            if key not in data:
                return False, None

        return True, data

    except:
        return False, None


# 🔥 THIS WAS MISSING (ADD THIS)
def fallback(cleaned_text):
    return {
        "intent": "unknown",
        "cleaned_query": cleaned_text,
        "entities": [],
        "missing_info": [],
        "confidence": 0.3
    }