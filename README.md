# 🌤️ AI Weather Agent using OpenRouter

An intelligent **Agentic AI Weather Assistant** that can understand user queries, decide when to use external tools, fetch real-time weather information, and provide natural language responses.

This project demonstrates an AI agent workflow using:

- **OpenRouter LLM** for reasoning and decision making
- **OpenWeather API** as an external weather tool
- **Tool Calling** for accessing real-world data
- **Memory System** for maintaining conversation context


---

# 📌 Project Overview

Traditional chatbots only generate responses based on their training data.

This Weather Agent works differently:

1. User asks a weather-related question.
2. The LLM analyzes the request.
3. The agent decides whether a weather tool is required.
4. The weather tool fetches live data from OpenWeather API.
5. The LLM processes the result.
6. The agent returns a meaningful response.

This follows an **Agentic AI architecture** where the LLM can reason and use external tools.


---

# ✨ Features

## 🤖 AI Agent Capability
- Understands natural language queries.
- Uses LLM reasoning through OpenRouter.
- Decides when to call the weather tool.

## 🌎 Real-Time Weather Information
Provides:

- Temperature
- Feels like temperature
- Weather condition
- Humidity
- Wind speed
- Country information

## 🔧 Tool Calling
- Uses OpenRouter function calling.
- Connects LLM with external weather API.
- Dynamically executes tools based on user requests.

## 🧠 Conversation Memory
- Stores previous conversations.
- Maintains context between interactions.
- Saves chat history locally.

## 🛡️ Error Handling
Handles:
- Invalid city names
- API failures
- Connection issues
- Timeout errors


---

# 📂 Project Structure
