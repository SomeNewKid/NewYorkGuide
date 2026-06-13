# New York Guide

New York Guide is a small Python command-line sample for exploring Google's
Agent Development Kit. It accepts a short travel request, asks local tools for
weather and activity suggestions, and prints a single-sentence recommendation.

> [!WARNING]
> This is an experimental project and should not be considered production-ready.

The project is intentionally small so the ADK workflow stays visible. The agent
does not choose an activity directly from its own knowledge. Instead, it calls a
weather tool first, then uses a second tool to choose an indoor or outdoor New
York activity.

## What It Does

The CLI accepts a prompt such as:

```powershell
.\.venv\Scripts\python.exe -m new_york_guide "What should I do in New York today?"
```

The agent then:

- creates an in-memory ADK session
- sends the user's prompt to a Gemini-backed ADK agent
- calls the `get_weather` tool for the requested city
- calls `get_good_weather_activity` when the weather is clear
- calls `get_bad_weather_activity` when the weather is rainy
- prints a single-sentence activity suggestion

The sample tools only support cities whose name starts with `New York`. Requests
for unsupported cities return tool errors, and the agent is instructed to
suggest staying home.

## Requirements

- Python 3.11.
- PowerShell on Windows.
- A `GOOGLE_API_KEY` environment variable for Gemini model calls.

## Setup

Create the virtual environment and install the project with development
dependencies:

```powershell
.\scripts\setup-dev.ps1
```

The setup script expects Python 3.11 at the path configured in
`scripts\setup-dev.ps1`.

## Running

Run the guide from the repository root:

```powershell
.\.venv\Scripts\python.exe -m new_york_guide "What should I do in New York today?"
```

Example output:

```text
Called `get_weather` tool for city 'New York'
Called `get_good_weather_activity` tool for city 'New York'
Since the weather in New York is clear and sunny, walk across Brooklyn Bridge.
```

The debug lines show which tools were called. Weather and activity choices can
vary between runs because the sample tools use random local responses.

## Development Checks

Run formatting, linting, type checking, and tests:

```powershell
.\scripts\check.ps1
```

This runs:

- `ruff format .`
- `ruff check .`
- `pyright`
- `pytest`

## Project Structure

```text
src/new_york_guide/
  __main__.py  Package entry point for python -m new_york_guide
  agent.py     ADK agent setup, local tools, runner, and CLI entry point

tests/
  test_smoke.py

scripts/
  setup-dev.ps1
  check.ps1
```

## Notes

This project is an ADK learning exercise, not a real travel-planning system.
The weather and activity tools are deliberately simple and local: they return
random sample data for New York and errors for other cities.

Agent behavior and final wording can vary between runs because tool selection
and final response generation are model-driven. Gemini API calls may incur usage
costs.

## Third-Party Notices

This project has a direct runtime dependency on the `google-adk` Python package.
See the package's PyPI license metadata for full license and notice terms.

## License

GNU General Public License v3.0. See the `LICENSE` file for details.
