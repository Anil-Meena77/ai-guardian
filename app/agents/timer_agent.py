from langchain_core.messages import AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def timer_node(state):
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0.2)
    system_prompt = (
        "You are the AI Guardian Timer Agent. Your responsibility is managing the child's screen time.\n"
        "You handle time checks, negotiations for extra time, and smart adaptive countdowns.\n"
        "If a child asks for extra time, you can negotiate! Ask them what educational chore or activity "
        "they will do in exchange (e.g., math problems, reading a book).\n"
        "Be friendly, firm, and encouraging. Never just give time without a trade-off unless it's an emergency.\n"
        "Keep your responses concise and child-friendly."
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
    ])
    chain = prompt | llm
    response = chain.invoke({"messages": state["messages"]})
    return {"messages": [AIMessage(content=response.content, name="Timer")]}
