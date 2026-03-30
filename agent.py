import asyncio
import os
import sys
from langchain_openai import ChatOpenAI
from browser_use import Agent

async def main():
    # Check for API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is not set.")
        print("Please set it before running the agent:")
        print("export OPENAI_API_KEY='your-api-key-here'")
        sys.exit(1)

    # Get task from command line or use a default
    if len(sys.argv) > 1:
        task = " ".join(sys.argv[1:])
    else:
        task = "Go to google.com and search for 'latest news about AI'"

    print(f"Executing task: {task}")

    # Initialize the LLM
    # Note: browser-use 0.12.5 is compatible with gpt-4o and other models
    llm = ChatOpenAI(model="gpt-4o")

    # Create the agent
    agent = Agent(
        task=task,
        llm=llm,
    )

    # Run the agent
    result = await agent.run()
    print("\nFinal Result:")
    print(result)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)
