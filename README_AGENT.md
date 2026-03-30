# Chrome Control AI Agent

This agent uses the `browser-use` library and OpenAI's GPT-4o model to control a Chrome browser and perform tasks as specified by the user.

## Prerequisites

- Python 3.9 or higher
- An OpenAI API Key

## Setup

1.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

2.  **Install Playwright browsers:**

    ```bash
    playwright install chromium
    ```

3.  **Set your OpenAI API Key:**

    ```bash
    export OPENAI_API_KEY='your-api-key-here'
    ```

## Usage

You can run the agent and provide a task as a command-line argument:

```bash
python3 agent.py "Search for the weather in London and give me a summary"
```

If you don't provide a task, the agent will execute a default task (searching for AI news).

### Examples

- `python3 agent.py "Find the top 5 trending repositories on GitHub today"`
- `python3 agent.py "Go to news.ycombinator.com and list the titles of the first 3 posts"`
- `python3 agent.py "Search for 'best pizza in New York' and find the rating of the first result"`

## How it works

The agent uses the `browser-use` library to:
1.  Navigate the web using a real browser (via Playwright).
2.  Extract structural information from the page.
3.  Use an LLM (GPT-4o via LangChain) to decide the next action based on the task and the current page state.
4.  Execute actions (click, type, scroll, etc.) until the task is complete.
