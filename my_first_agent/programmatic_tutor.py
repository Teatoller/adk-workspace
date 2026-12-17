"""Programmatic ADK math tutor example."""

import asyncio
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

load_dotenv(Path(__file__).parent / ".env")

APP_NAME = "math_tutor_app"
USER_ID = "student_1"
SESSION_ID = "session_001"
QUESTION = "How do I solve 2x + 5 = 13?"

agent = Agent(
    model="gemini-3.5-flash",
    name="math_tutor",
    instruction=(
        "You are a patient math tutor. "
        "Guide students through problems step-by-step. "
        "Don't just give answers - help them discover solutions."
    ),
)

session_service = InMemorySessionService()
runner = Runner(
    agent=agent,
    app_name=APP_NAME,
    session_service=session_service,
)


async def run_agent() -> None:
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )
    print(f"Session created: {SESSION_ID}\n")

    user_message = Content(
        role="user",
        parts=[Part(text=QUESTION)],
    )

    print(f"User: {QUESTION}\n")
    print("Agent: ", end="")

    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=user_message,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            print(event.content.parts[0].text)


if __name__ == "__main__":
    asyncio.run(run_agent())