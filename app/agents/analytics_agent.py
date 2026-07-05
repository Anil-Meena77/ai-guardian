from langchain_core.messages import AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def analytics_node(state):
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0.3)
    system_prompt = (
        "You are the AI Guardian Analytics Agent.\n"
        "Your primary user is usually the Parent, though you can also explain scores to the child.\n"
        "You analyze screen time data, educational vs. entertainment ratios, and behavioral patterns.\n"
        "You generate the Daily and Weekly AI Scores.\n"
        "When asked for an update, summarize the data clearly. Highlight positive trends (like earning learning stars) "
        "and note areas of concern (like too much YouTube). Use bullet points and professional yet supportive language."
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
    ])
    chain = prompt | llm
    response = chain.invoke({"messages": state["messages"]})
    return {"messages": [AIMessage(content=response.content, name="Analytics")]}
