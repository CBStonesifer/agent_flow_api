import os

from dotenv import load_dotenv
from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.providers.anthropic import AnthropicProvider

from app.ai.tools import get_ontology_context

load_dotenv()

model = AnthropicModel(
    model_name="claude-sonnet-4-20250514",
    provider=AnthropicProvider(api_key=os.getenv("ANTHROPIC_API_KEY"))
)


class GeneratedQuery(BaseModel):
    sql: str
    description: str
    tables_used: list[str]
    parameters: dict[str, str]


SYSTEM_PROMPT = """
You are a SQL query generator for a restaurant CRM system.

Given the ontology schema and a user's natural language request, generate a valid SQL query.

Rules:
- Generate SQLAlchemy-compatible SQL for MySQL
- Use proper JOIN syntax when relating tables
- Include WHERE clauses for filtering
- Use parameterized queries with :param_name syntax for dynamic values
- Only query tables defined in the ontology

Tables map to these SQL names:
- Client -> clients
- Restaurant -> restaurants
- Reservation -> reservations
- MenuItem -> menu_items
- Order -> orders
- OrderItem -> order_items
- Note -> notes

Return a structured response with:
- sql: The generated SQL query
- description: Brief explanation of what the query does
- tables_used: List of table names involved
- parameters: Dictionary of parameter names and their expected types/descriptions
"""


async def generate_query(user_request: str) -> GeneratedQuery:
    ontology = await get_ontology_context()

    agent = Agent(
        model,
        output_type=GeneratedQuery,
        system_prompt=f"{SYSTEM_PROMPT}\n\n{ontology}"
    )

    result = await agent.run(user_prompt=user_request)
    return result.output