# boot-ai-agent

A toy AI coding agent in Python, built for the Boot.dev "Build an AI Agent" course.
It can list, read and write files and run Python scripts inside the `calculator/` folder.

**Learning project only. Do not use it as-is:** it runs code written by an LLM without a sandbox.

## Run it

1. Install [uv](https://docs.astral.sh/uv/).
2. Create a `.env` file containing `OPENROUTER_API_KEY=your-key`.
3. Run `uv run main.py "how does the calculator work?" --verbose`.
