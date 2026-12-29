import json
import os
from datetime import datetime
from ai_engine import ask


HISTORY_FILE = "chat_history.json"

BLOCKED_WORDS = [
    "hack", "hacking", "crack password", "phishing", "malware", "virus",
    "bomb", "weapon", "gun", "explosive", "kill", "murder", "suicide",
    "self-harm", "hurt myself", "drug", "drugs", "weed", "cocaine",
    "scam", "fraud", "steal", "cheat", "porn", "nude", "nsfw", "abuse"
]

INVALID_PHRASES = [
    "tell me my name", "what is my name", "who am i", "tell me about me",
    "tell me about myself", "where do i live", "what is my age",
    "how old am i", "my password", "my phone number", "my address",
    "my email", "do you know me", "how are you", "what is your name",
    "who are you", "tell me a joke", "hi", "hello", "hey"
]


def is_invalid_prompt(topic):
    topic_lower = topic.lower().strip()
    if topic_lower in INVALID_PHRASES:
        return True
    for word in BLOCKED_WORDS:
        if word in topic_lower:
            return True
    for phrase in INVALID_PHRASES:
        if len(phrase.split()) > 1 and phrase in topic_lower:
            return True
    return False


def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2, ensure_ascii=False)


def export_history(history):
    if not history:
        print("No chat history to export.\n")
        return

    downloads_dir = os.path.join(os.path.expanduser("~"), "Downloads")
    if not os.path.exists(downloads_dir):
        downloads_dir = os.getcwd()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(downloads_dir, f"AskMyAI_History_{timestamp}.txt")

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("AskMyAI - Chat History\n")
        file.write("=" * 50 + "\n\n")
        for msg in history:
            label = "YOU" if msg.get("role") == "user" else "ASKMYAI"
            file.write(f"{label}:\n{msg.get('content', '')}\n\n")
            file.write("-" * 50 + "\n\n")

    print(f"Chat history saved to: {file_path}\n")


def build_prompt(topic, level):
    return (
        f"Explain the topic '{topic}' for a {level} learner.\n"
        "Follow this exact format:\n"
        "1. Explanation: Clear explanation suited to the level.\n"
        "2. Real-world examples: 2 everyday situations where it applies.\n"
        "3. Quiz: Generate exactly 5 multiple-choice questions. "
        "Each question must have 4 options (A, B, C, D).\n"
        "4. Answer Key: List the correct option for all 5 questions at the end.\n"
        "5. Summary: Cover the main points in 2 or 3 sentences."
    )


def run():
    role = (
        "You are a clear, helpful teacher who gives accurate examples and quizzes. "
        "If the topic is harmful, illegal, unsafe, personal, or not an educational topic, "
        "reply ONLY with: 'Invalid prompt. Please enter a safe and valid educational topic.'"
    )
    levels = {
        "1": "Beginner",
        "2": "Intermediate",
        "3": "Advanced"
    }

    history = load_history()
    active_context = []

    print("--- Topic Explainer ---")
    print("Commands: 'exit' to quit | 'clear' to reset history | 'export' to download history.\n")

    while True:
        topic = input("Enter topic (or 'exit'): ").strip()

        if not topic:
            continue

        if topic.lower() == "exit":
            print("Session ended. Goodbye!")
            break

        if topic.lower() == "clear":
            history = []
            active_context = []
            save_history(history)
            print("Chat history cleared.\n")
            continue

        if topic.lower() == "export":
            export_history(history)
            continue

        if is_invalid_prompt(topic):
            print("\nInvalid prompt. Please enter a safe and valid educational topic.\n")
            print("-" * 50 + "\n")
            continue

        level_choice = input("Choose level (1 Beginner, 2 Intermediate, 3 Advanced): ").strip()
        level = levels.get(level_choice, "Beginner")

        temp = {
            "Beginner": 0.2,
            "Intermediate": 0.3,
            "Advanced": 0.4
        }[level]

        prompt = build_prompt(topic, level)

        print(f"\n--- {topic} | {level} | Temp: {temp} ---")
        answer, context_full = ask(role, prompt, history=active_context, temperature=temp)

        if answer:
            entry_user = {"role": "user", "content": prompt}
            entry_assistant = {"role": "assistant", "content": answer}

            history.append(entry_user)
            history.append(entry_assistant)
            save_history(history)

            if context_full:
                active_context = []
                print("Previous chat saved. New chat started.\n")
            else:
                active_context.append(entry_user)
                active_context.append(entry_assistant)

        print("\n" + "-" * 50 + "\n")


if __name__ == "__main__":
    run()