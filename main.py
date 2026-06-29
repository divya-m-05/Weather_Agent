import os
import json
import requests
from dotenv import load_dotenv

from tools import get_weather
from memory import load_memory, save_memory
from prompts import SYSTEM_PROMPT

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL = "openai/gpt-oss-20b:free"
# You can also try:
# MODEL = "google/gemini-2.5-flash"
# MODEL = "openai/gpt-4.1-mini"

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city"
                    }
                },
                "required": ["city"]
            }
        }
    }
]

TOOL_FUNCTIONS = {
    "get_weather": get_weather
}


def call_llm(messages):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "Weather Agent"
    }

    payload = {
        "model": MODEL,
        "messages": messages,
        "tools": TOOLS,
        "tool_choice": "auto"
    }

    response = requests.post(
        OPENROUTER_URL,
        headers=headers,
        json=payload
    )

    if response.status_code != 200:
        print("OpenRouter Error:")
        print(response.text)
        response.raise_for_status()

    return response.json()


def run_tool(tool_call):
    tool_name = tool_call["function"]["name"]

    arguments = json.loads(tool_call["function"]["arguments"])

    if tool_name in TOOL_FUNCTIONS:
        result = TOOL_FUNCTIONS[tool_name](**arguments)
        return json.dumps(result)

    return json.dumps({"error": "Unknown tool"})


def agent_loop(user_input):
    memory = load_memory()

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(memory)

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    while True:

        result = call_llm(messages)

        message = result["choices"][0]["message"]

        # Tool call
        if message.get("tool_calls"):

            messages.append(message)

            for tool_call in message["tool_calls"]:

                tool_result = run_tool(tool_call)

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call["id"],
                        "content": tool_result
                    }
                )

            # Continue loop so the model receives tool output
            continue

        # Final answer
        answer = message.get("content")

        if not answer:
            answer = "Sorry, I couldn't generate a response."

        messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        save_memory(messages[1:])

        return answer


if __name__ == "__main__":

    print("=" * 40)
    print("🌤️ Weather Agent")
    print("Type 'exit' to quit")
    print("=" * 40)

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        try:
            response = agent_loop(user_input)
            print("\nAgent:", response)

        except Exception as e:
            print("\nError:", e)