from pipeline.pipeline import run_pipeline

if __name__ == "__main__":
    while True:
        user_input = input("\nEnter your query: ")

        # 🔥 EXIT CONDITION
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Exiting... Bye 👋")
            break

        final_prompt = run_pipeline(user_input)

        print("\n[6] Final Prompt Sent to LLM:")
        print(final_prompt)