# main.py

from agent.agent_loop import run_agent

def main():
    conversation_history = []

    print("=" * 40)
    print("  Productivity AI Agent (Gemini)")
    print("=" * 40)
    print("Commands you can try:")
    print("  - Add a task")
    print("  - View my tasks")
    print("  - Create my schedule")
    print("  - Mark task 1 as done")
    print("  - Suggest improvements")
    print("  - Delete task 2")
    print("\nType 'quit' to exit.")
    print("=" * 40)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Agent: Goodbye! Stay productive!")
            break

        try:
            response, conversation_history = run_agent(
                user_input=user_input,
                conversation_history=conversation_history,
            )
            print(f"\nAgent: {response}")

        except Exception as e:
            print(f"\nError: {e}")
            print("Something went wrong. Please try again.")

if __name__ == "__main__":
    main()
