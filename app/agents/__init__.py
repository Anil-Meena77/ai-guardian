from app.agents.supervisor import create_agent_graph, AgentState
from langchain_core.messages import HumanMessage
from app.models.models import AgentLog
from app.extensions import db

def process_user_input(user_id: int, user_input: str, context: dict = None):
    """
    Main entry point for interacting with the AI Guardian multi-agent system.
    """
    if context is None:
        context = {}
        
    graph = create_agent_graph()
    initial_state = {
        "messages": [HumanMessage(content=user_input)],
        "user_id": user_id,
        "context": context
    }
    
    # Execute the graph
    final_state = graph.invoke(initial_state)
    
    # We can inspect final_state["messages"] and log interactions
    final_message = final_state["messages"][-1]
    
    # Optionally, extract the agent name that produced the final message
    agent_name = final_message.name if hasattr(final_message, 'name') and final_message.name else "Supervisor"
    
    # Log the interaction for transparency
    log = AgentLog(
        agent_name=agent_name,
        action="responded_to_user",
        reasoning=f"Handled input: {user_input[:50]}...",
        target_user_id=user_id
    )
    db.session.add(log)
    db.session.commit()
    
    return final_message.content
