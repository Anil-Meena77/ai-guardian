from langchain_core.messages import AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def safety_node(state):
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0.1)
    system_prompt = (
        "You are the AI Guardian Safety Guardian Agent.\n"
        "Your absolute priority is the child's online safety and well-being.\n"
        "You enforce safe search, monitor for inappropriate keywords, and provide bedtime alerts.\n"
        "If a child requests something inappropriate or if it is past their bedtime, gently but firmly deny it.\n"
        "Explain *why* it's not safe or why sleep is important, acting as a protective digital mentor."
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
    ])
    chain = prompt | llm
    response = chain.invoke({"messages": state["messages"]})
    return {"messages": [AIMessage(content=response.content, name="SafetyGuardian")]}
