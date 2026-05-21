"""LangGraph agent definition for the Kaji chatbot."""

from langchain_openai import ChatOpenAI
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from agent.config import OPENAI_API_KEY, OPENAI_MODEL, SYSTEM_PROMPT
from agent.memory import create_checkpointer
from agent.tools import ALL_TOOLS


def _build_graph() -> StateGraph:
    """Build the LangGraph state graph for the agent."""
    llm = ChatOpenAI(
        model=OPENAI_MODEL,
        api_key=OPENAI_API_KEY,
        streaming=True,
    )
    llm_with_tools = llm.bind_tools(ALL_TOOLS)

    def chatbot(state: MessagesState) -> dict:
        system_message = {"role": "system", "content": SYSTEM_PROMPT}
        messages = [system_message] + state["messages"]
        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}

    graph = StateGraph(MessagesState)
    graph.add_node("chatbot", chatbot)
    graph.add_node("tools", ToolNode(tools=ALL_TOOLS))

    graph.add_edge(START, "chatbot")
    graph.add_conditional_edges("chatbot", tools_condition)
    graph.add_edge("tools", "chatbot")

    return graph


def create_agent(thread_id: str = "default"):
    """Create a compiled agent with persistent memory.

    Args:
        thread_id: Unique identifier for the conversation thread.
                   Different thread_ids maintain separate conversation histories.

    Returns:
        A tuple of (compiled_graph, config) ready to invoke.
    """
    graph = _build_graph()
    checkpointer = create_checkpointer()
    compiled = graph.compile(checkpointer=checkpointer)
    config = {"configurable": {"thread_id": thread_id}}
    return compiled, config


def chat(user_message: str, thread_id: str = "default") -> str:
    """Send a message to the agent and get a response.

    Args:
        user_message: The user's input message.
        thread_id: Conversation thread identifier for memory isolation.

    Returns:
        The agent's text response.
    """
    agent, config = create_agent(thread_id)
    result = agent.invoke(
        {"messages": [{"role": "user", "content": user_message}]},
        config=config,
    )
    return result["messages"][-1].content
