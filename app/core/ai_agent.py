from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults

from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage

from app.config.settings import settings

def get_response_from_ai_agents(llm_id, query, allow_search, system_prompt):
    llm = ChatGroq(model=llm_id)
    tools = [TavilySearchResults(max_results=2)] if allow_search else []

    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=system_prompt
    )

    if isinstance(query, list):
        user_text = query[-1] if query else ""
    else:
        user_text = str(query)

    state = {"messages": [("user", user_text)]}
    response = agent.invoke(state)
    messages = response.get("messages") or []
    ai_messages = [
        message.content
        for message in messages
        if isinstance(message, AIMessage) and message.content
    ]
    return ai_messages[-1] if ai_messages else "No response generated."