# memory.py

import json
import os

MEMORY_FILE = "memory.json"


def load_memory():
    """
    Load previous conversation history.
    """

    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r") as file:
            return json.load(file)

    except Exception:
        return []


def save_memory(messages):
    """
    Save conversation history.

    messages:
    List of user, assistant, and tool messages.
    """

    try:
        with open(MEMORY_FILE, "w") as file:
            json.dump(
                messages,
                file,
                indent=4
            )

    except Exception as e:
        print("Memory save error:", e)


def clear_memory():
    """
    Clear stored conversation.
    """

    if os.path.exists(MEMORY_FILE):
        os.remove(MEMORY_FILE)