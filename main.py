from agent import run_agent


print("=" * 45)
print("       SIMPLE MULTI-TOOL AI AGENT")
print("=" * 45)

print("\nAvailable tools:")
print("1. Calculator")
print("2. Weather")
print("3. Save Notes")
print("4. Retrieve Notes")

print("\nType 'exit' to stop the agent.\n")


while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Agent stopped.")
        break

    try:

        response = run_agent(user_input)

        print("\nAI Agent:", response)
        print()

    except Exception as error:

        print("Error:", error)