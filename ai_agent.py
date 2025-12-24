# ai_agent.py
from dotenv import load_dotenv
load_dotenv()

import os
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
import warnings

# Filter out the specific Pydantic/LangChain shadowing warnings
warnings.filterwarnings("ignore", message='Field name ".*" shadows an attribute in parent "BaseTool"')

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


def get_response_from_ai_agent(
    llm_id: str,
    query: str,
    allow_search: bool,
    system_prompt: str,
    provider: str,
):
    # Select LLM
    if provider == "Groq":
        llm = ChatGroq(
            model=llm_id,
            groq_api_key=GROQ_API_KEY
        )
    elif provider == "OpenAI":
        llm = ChatOpenAI(
            model=llm_id,
            api_key=OPENAI_API_KEY
        )
    else:
        raise ValueError("Invalid provider")

    # Tools
    tools = []
    if allow_search:
        tools.append(
            TavilySearch(
                api_key=TAVILY_API_KEY,
                max_results=2
            )
        )

    # Create agent
    agent = create_react_agent(
        model=llm,
        tools=tools
    )

    # Correct message types
    state = {
        "messages": [
            SystemMessage(content=system_prompt),
            HumanMessage(content=query),
        ]
    }

    response = agent.invoke(state)

    for msg in reversed(response["messages"]):
        if isinstance(msg, AIMessage):
            return msg.content

    return "No response generated."
