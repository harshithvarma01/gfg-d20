import asyncio
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

from browser_use import Agent
from browser_use.llm.google import ChatGoogle

async def main():
    # Initialize Gemini LLM using browser_use's Google implementation
    llm = ChatGoogle(
        model="gemini-1.5-pro",
        api_key=os.getenv('GOOGLE_API_KEY')
    )

    # Define the task
    task = "Search Google for 'what is browser automation' and tell me the top 3 results"

    # Create the agent
    agent = Agent(task=task, llm=llm)

    # Run the agent and collect history
    history = await agent.run()

    # ===========================
    # Print ALL history details
    # ===========================
    print("\n===== Execution History =====")

    print("\n📌 Visited URLs:")
    print(history.urls())

    print("\n📸 Screenshot Paths:")
    print(history.screenshot_paths())

    print("\n🖼️ Screenshots (Base64 encoded):")
    print(history.screenshots()[:1], "...")  # show only first screenshot

    print("\n⚡ Action Names:")
    print(history.action_names())

    print("\n📑 Extracted Content:")
    print(history.extracted_content())

    print("\n❌ Errors:")
    print(history.errors())

    print("\n🧠 Model Actions:")
    print(history.model_actions())

    print("\n📝 Model Outputs:")
    print(history.model_outputs())

    print("\n➡️ Last Action:")
    print(history.last_action())

    print("\n🏁 Final Result:")
    print(history.final_result())

    print("\n✅ Is Done?")
    print(history.is_done())

    print("\n✅ Is Successful?")
    print(history.is_successful())

    print("\n🚨 Has Errors?")
    print(history.has_errors())

    print("\n🧠 Model Thoughts:")
    print(history.model_thoughts())

    print("\n🔎 Action Results:")
    print(history.action_results())

    print("\n📜 Action History:")
    print(history.action_history())

    print("\n⏳ Number of Steps:")
    print(history.number_of_steps())

    print("\n⏱️ Total Duration (seconds):")
    print(history.total_duration_seconds())

    print("\n📂 Structured Output (if any):")
    print(history.structured_output)

if __name__ == "__main__":
    asyncio.run(main())
