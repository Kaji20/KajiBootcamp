"""Command-line interface for the Kaji Agent."""

import argparse
import sys
import uuid

from agent.config import OPENAI_API_KEY


def main() -> None:
    """Run the Kaji Agent in interactive CLI mode."""
    parser = argparse.ArgumentParser(description="Kaji Agent - AI Chatbot with Memory")
    parser.add_argument(
        "--thread",
        type=str,
        default=None,
        help="Conversation thread ID. Reuse to continue a previous conversation.",
    )
    parser.add_argument(
        "--new",
        action="store_true",
        help="Start a new conversation thread (generates a random ID).",
    )
    args = parser.parse_args()

    if not OPENAI_API_KEY:
        print("Error: OPENAI_API_KEY is not set.")
        print("Copy .env.example to .env and add your key, or export it directly.")
        sys.exit(1)

    # Lazy import so missing API key is caught before heavy imports
    from agent.graph import create_agent

    thread_id = args.thread
    if args.new or thread_id is None:
        thread_id = uuid.uuid4().hex[:8]

    print(f"Kaji Agent | Thread: {thread_id}")
    print("Type 'quit' or 'exit' to end the conversation.")
    print("Type 'new' to start a fresh conversation thread.")
    print("-" * 50)

    agent, config = create_agent(thread_id)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        if user_input.lower() == "new":
            thread_id = uuid.uuid4().hex[:8]
            agent, config = create_agent(thread_id)
            print(f"\nStarted new conversation | Thread: {thread_id}")
            continue

        try:
            result = agent.invoke(
                {"messages": [{"role": "user", "content": user_input}]},
                config=config,
            )
            response = result["messages"][-1].content
            print(f"\nKaji: {response}")
        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()
