import requests
from config import OLLAMA_URL, MODEL_NAME
from refiner.prompt_template import SYSTEM_PROMPT

def refine_prompt(user_input):
    full_prompt = SYSTEM_PROMPT + "\n\nInput: " + user_input + "\nOutput:"

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": full_prompt,
            "stream": False
        }
    )

    result = response.json()["response"].strip()

    # 🔥 Strong Fix
    if "}" not in result:
        result += "}"
    else:
        result = result[:result.rfind("}") + 1]

    return result