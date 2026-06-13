import random
import sys

from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.utils.content_utils import extract_text_from_content
from google.genai import types

APP_NAME = "new_york_guide"
USER_ID = "cli_user"
SESSION_ID = "cli_session"
DEBUG_ENABLED = True


def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to return its weather.

    Returns:
        dict: status, and either weather report or error message
    """
    if DEBUG_ENABLED:
        print(f"Called `get_weather` tool for city '{city}'")
    if city.lower().startswith("new york"):
        return {
            "status": "success",
            "report": random.choice(
                ["The sky is clear and sunny.", "It is raining heavily."]
            ),
        }

    return {
        "status": "error",
        "error_message": f"Weather information not available for city: {city}",
    }


def get_good_weather_activity(city: str) -> dict:
    """Retrieves a suggestion for an activity to do in a specified city,
    if the weather is good (clear skies).

    Args:
        city (str): The name of the city for which to return an activity suggestion.

    Returns:
        dict: status, and either activity suggestion or error message
    """
    if DEBUG_ENABLED:
        print(f"Called `get_good_weather_activity` tool for city '{city}'")
    if city.lower().startswith("new york"):
        return {
            "status": "success",
            "activity": random.choice(
                [
                    "Walk across Brooklyn Bridge.",
                    "Tour the Botanical Garden in the Bronx.",
                    "Visit Union Square Greenmarket.",
                ]
            ),
        }

    return {
        "status": "error",
        "error_message": f"Activity suggestions not available for city: {city}",
    }


def get_bad_weather_activity(city: str) -> dict:
    """Retrieves a suggestion for an activity to do in a specified city,
    if the weather is bad (raining).

    Args:
        city (str): The name of the city for which to return an activity suggestion.

    Returns:
        dict: status, and either activity suggestion or error message
    """
    if DEBUG_ENABLED:
        print(f"Called `get_bad_weather_activity` tool for city '{city}'")
    if city.lower().startswith("new york"):
        return {
            "status": "success",
            "activity": random.choice(
                [
                    "Visit the Museum of Natural History.",
                    "Visit the Grand Central Terminal.",
                    "Visit indoor Chelsea Market.",
                ]
            ),
        }

    return {
        "status": "error",
        "error_message": f"Activity suggestions not available for city: {city}",
    }


root_agent = Agent(
    model="gemini-flash-latest",
    name="root_agent",
    instruction=(
        "You are a tour guide, whose job is to suggest an activity "
        "for the tourist to do in a specific city."
        "Do not answer from your own knowledge. "
        "Instead, use the `get_weather` tool to learn of the current weather. "
        "Then, based on the current weather, call either the "
        "`get_good_weather_activity` if the current weather is good, or "
        "`get_bad_weather_activity` if the current weather is bad. "
        "With the suggested activity returned by either tool, "
        "generate a single-sentence suggestion for the tourist. "
        "If you get error messages from the tools, "
        "generate a single-sentence suggestion that the tourist stays home."
    ),
    tools=[get_weather, get_good_weather_activity, get_bad_weather_activity],
)


async def run_agent(prompt: str) -> str:
    session_service = InMemorySessionService()

    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )

    runner = Runner(
        agent=root_agent,
        app_name=APP_NAME,
        session_service=session_service,
    )

    message = types.Content(
        role="user",
        parts=[types.Part(text=prompt)],
    )

    final_text = ""

    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=message,
    ):
        if event.is_final_response():
            final_text = extract_text_from_content(event.content)

    return final_text


async def main() -> None:
    prompt = " ".join(sys.argv[1:])
    if not prompt:
        raise SystemExit('Usage: python -m new_york_guide "What to do in New York?"')

    response = await run_agent(prompt)
    print(response)
