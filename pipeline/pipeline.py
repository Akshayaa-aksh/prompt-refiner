from preprocessing.cleaner import preprocess
from refiner.llm_refiner import refine_prompt
from validation.validator import validate_output, fallback

def run_pipeline(user_input):

    if user_input.lower() in ["exit", "quit", "bye"]:
        return "Session Ended"

    print("\n[1] Raw Input:", user_input)

    cleaned = preprocess(user_input)
    print("[2] Cleaned:", cleaned)

    refined = refine_prompt(cleaned)
    print("[3] LLM Output:", refined)

    is_valid, data = validate_output(refined)

    if not is_valid or data["intent"] == "":
        print("[4] Using fallback...")
        data = fallback(cleaned)

    print("[5] Final JSON:", data)

    final_prompt = f"""
User Intent: {data['intent']}
User Query: {data['cleaned_query']}
Missing Info: {data['missing_info']}
"""

    return final_prompt