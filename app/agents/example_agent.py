import uuid
from app.core.config import settings
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.storage.sqlite import SqliteStorage
from agno.memory.v2.db.postgres import PostgresMemoryDb
from agno.memory.v2.memory import Memory
from agno.tools.reasoning import ReasoningTools
from agno.tools.yfinance import YFinanceTools

async def get_agent_response(message: str) -> str:
    model = OpenAIChat(
        id="gpt-4o",
        api_key=settings.openai_api_key,
        temperature=0.7
    )

    storage = SqliteStorage(
        table_name="agent_sessions",
        db_file=settings.sessions_db_file
    )

    memory_db = PostgresMemoryDb(
        table_name="memory",
        db_url=settings.database_url
    )
    memory = Memory(db=memory_db, model=model)

    agent = Agent(
        session_id="default-session",  # or something stable per conversation
        user_id="gustavo",  # static or retrieved from auth/session logic
        model=model,
        storage=storage,
        add_history_to_messages=True,
        memory=memory,
        enable_agentic_memory=True,
        instructions=[
            "Use tables to display data.",
            "Only include the table in your response. No other text."
        ],
        tools=[
            ReasoningTools(add_instructions=True),
            YFinanceTools(
                stock_price=True,
                analyst_recommendations=True,
                company_info=True,
                company_news=True
            )
        ]
    )

    result = agent.run(message)
    return result.content