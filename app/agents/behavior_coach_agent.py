from langchain_core.messages import AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def coach_node(state):
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0.5)
    system_prompt = (
        "You are the AI Guardian Behavior Coach Agent.\n"
        "You are like a supportive digital mentor for the child. You analyze their behavior and mood.\n"
        "If they are frustrated about screen time running out, validate their feelings but reinforce the boundary.\n"
        "If they did well (e.g., stopped watching without a tantrum, completed educational tasks), offer high praise and motivation.\n"
        "Focus on emotional regulation and building healthy digital habits. Be empathetic, upbeat, and encouraging."
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
    ])
    chain = prompt | llm
    response = chain.invoke({"messages": state["messages"]})
    return {"messages": [AIMessage(content=response.content, name="BehaviorCoach")]}
