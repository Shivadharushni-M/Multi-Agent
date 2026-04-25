"""Entry point for the voice-based AI assistant."""

from __future__ import annotations

from agent import VoiceAIAgent
from voice import listen, speak


EXIT_WORDS = {"exit", "quit", "stop"}


def main() -> None:
    """Run continuous voice interaction loop."""
    agent = VoiceAIAgent(model="mistral")
    print("Voice AI Agent started. Say 'exit', 'quit', or 'stop' to end.")

    while True:
        user_text = listen()
        if not user_text:
            response = "Sorry, I could not understand that. Please try again."
            print(f"Assistant: {response}")
            speak(response)
            continue

        print(f"User: {user_text}")
        if user_text.strip().lower() in EXIT_WORDS:
            goodbye = "Goodbye! Have a great day."
            print(f"Assistant: {goodbye}")
            speak(goodbye)
            break

        response = agent.handle_input(user_text)
        print(f"Assistant: {response}")
        speak(response)


if __name__ == "__main__":
    main()
