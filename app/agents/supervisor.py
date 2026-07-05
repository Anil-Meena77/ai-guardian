from typing import Annotated, Literal, TypedDict, List
from langchain_core.messages import BaseMessage
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from pydantic import BaseModel, Field
import operator
import os

class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], operator.add]
    next: str
    user_id: int
    context: dict

class RouteResponse(BaseModel):
    next: str = Field(description="The next agent to route to, or 'FINISH'")

def supervisor_node(state: AgentState):
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0)
    
    members = ["Timer", "ContentCurator", "SafetyGuardian", "Analytics", "BehaviorCoach"]
    options = members + ["FINISH"]
    
    system_prompt = (
        "You are the AI Guardian Supervisor. You coordinate a team of specialized AI agents to manage "
        "a kid's screen time, safety, and behavior, as well as providing insights to parents.\n"
        "Your team members are:\n"
        "- Timer: Manages countdowns, smart adaptive time limits, and negotiation of extra time.\n"
        "- ContentCurator: Recommends educational and safe content.\n"
        "- SafetyGuardian: Enforces safe mode, blocks inappropriate content, and bedtime alerts.\n"
        "- Analytics: Generates daily/weekly AI scores and parent dashboard insights.\n"
        "- BehaviorCoach: Analyzes child's behavior, gives motivational feedback, and handles emotional support.\n\n"
        "Given the conversation and context, determine which agent should respond next. "
        "If the user's request has been fully answered or no further action is needed, output FINISH."
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
        ("system", "Given the conversation above, who should act next? Select one of: {options}")
    ])
    
    chain = prompt | llm.with_structured_output(RouteResponse)
    
    response = chain.invoke({
        "messages": state["messages"],
        "options": options
    })
    
    return {"next": response.next}

def create_agent_graph():
    from app.agents.timer_agent import timer_node
    from app.agents.content_curator_agent import curator_node
    from app.agents.safety_guardian_agent import safety_node
    from app.agents.analytics_agent import analytics_node
    from app.agents.behavior_coach_agent import coach_node

    workflow = StateGraph(AgentState)
    workflow.add_node("Supervisor", supervisor_node)
    workflow.add_node("Timer", timer_node)
    workflow.add_node("ContentCurator", curator_node)
    workflow.add_node("SafetyGuardian", safety_node)
    workflow.add_node("Analytics", analytics_node)
    workflow.add_node("BehaviorCoach", coach_node)

    members = ["Timer", "ContentCurator", "SafetyGuardian", "Analytics", "BehaviorCoach"]
    for member in members:
        workflow.add_edge(member, "Supervisor")

    conditional_map = {k: k for k in members}
    conditional_map["FINISH"] = END
    
    workflow.add_conditional_edges("Supervisor", lambda x: x["next"], conditional_map)
    workflow.set_entry_point("Supervisor")
    
    return workflow.compile()
