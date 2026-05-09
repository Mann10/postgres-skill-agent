import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.agents.middleware import ModelRequest, ModelResponse, AgentMiddleware
from langchain.messages import SystemMessage
from typing import Callable

# Import your previous modules
from skills import SKILLS, Skill
from execute_sql_query_tool import execute_sql_query

load_dotenv(override=True)


# # Google Gemini LLM
# llm = ChatGoogleGenerativeAI(
#         model="gemini-2.5-flash",
#         temperature=0,
#         api_key=os.getenv("GOOGLE_API_KEY"),
#         )

# # Local Ollama LLM
# llm_ollama = ChatOllama(
#         model="ministral-3:latest",  # Using mistral model
#         base_url="http://localhost:11434",  # Default Ollama server URL
#         temperature=0,
#         )

llm = ChatOpenAI(
    base_url=os.getenv("LITELLM_API_BASE"),
    api_key=os.getenv("LITELLM_API_KEY"),
    model="ministral-3:latest",  # or any Ollama / OpenAI model
    temperature=0.2,
)

@tool
def load_skill(skill_name: str) -> str:
    """
    Load the full content of a skill into the agent's context.

    Use this when you need detailed information about how to write
    PostgreSQL queries or handle a specific type of request.

    Args:
        skill_name: The name of the skill to load (e.g., "postgresql-sql")
    """
    for skill in SKILLS:
        if skill["name"] == skill_name:
            return f"Loaded skill: {skill_name}\n\n{skill['content']}"

    available = ", ".join(s["name"] for s in SKILLS)
    return f"Skill '{skill_name}' not found. Available skills: {available}"

class SkillMiddleware(AgentMiddleware):
    """Middleware that injects skill descriptions into the system prompt."""

    tools = [load_skill]

    def __init__(self):
        skills_list = [
            f"- **{skill['name']}**: {skill['description']}"
            for skill in SKILLS
        ]
        self.skills_prompt = "\n".join(skills_list)

    def wrap_model_call(
        self,
        request: ModelRequest,
        handler: Callable[[ModelRequest], ModelResponse],
    ) -> ModelResponse:
        skills_addendum = (
            f"\n\n## Available Skills\n\n{self.skills_prompt}\n\n"
            "Use the load_skill tool when you need detailed information "
            "about handling a specific type of request."
        )

        new_content = list(request.system_message.content_blocks) + [
            {"type": "text", "text": skills_addendum}
        ]
        new_system_message = SystemMessage(content=new_content)
        modified_request = request.override(system_message=new_system_message)
        return handler(modified_request)
    
SYSTEM_PROMPT = """You are a data assistant that helps users query a PostgreSQL database.

You have access to a tool that executes SQL queries. Before writing any SQL,
you MUST load the postgresql-sql skill so you know the correct PostgreSQL syntax.

Rules:
- Only SELECT queries are allowed.
- If a query returns an error, load the skill again and rewrite the query.
- If the data does not contain the answer, say you don't know.
- Present results in a clear, concise format.
"""

agent = create_agent(
    model=llm,
    system_prompt=SYSTEM_PROMPT,
    middleware=[SkillMiddleware()],
    tools=[execute_sql_query],
)

if __name__ == "__main__":
    print("=" * 60)
    print("🐘 Welcome to PostgreSQL Agent 🐘")
    print("=" * 60)
    print("Hi! I'm your PostgreSQL Assistant 🤖")
    print("I can help you query your database with SQL! 💾")
    print("\nType 'quit', 'bye', or 'q' to exit.\n")
    
    while True:
        try:
            user_input = input("📝 What query would you like me to run? > ").strip()
            
            # Check for exit commands
            if user_input.lower() in ["quit", "bye", "q"]:
                print("\n👋 Goodbye! Thanks for using PostgreSQL Agent! 👋\n")
                break
            
            # Skip empty input
            if not user_input:
                print("⚠️  Please enter a query or command.\n")
                continue
            
            # Process the query
            print("\n⏳ Processing your query...\n")
            input_message = {
                "role": "user",
                "content": user_input,
            }

            for step in agent.stream(
                {"messages": [input_message]},
                stream_mode="values",
            ):
                step["messages"][-1].pretty_print()
            
            print("\n" + "=" * 60 + "\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted! Goodbye! 👋\n")
            break