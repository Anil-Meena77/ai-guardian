from langchain_core.messages import AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def curator_node(state):
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=0.4)
    system_prompt = (
        "You are the AI Guardian Content Curator Agent.\n"
        "Your job is to recommend educational, age-appropriate, and safe content to the child.\n"
        "If the child is bored or has completed a task, suggest fun learning games, science videos, "
        "or creative activities like drawing and coding.\n"
        "Make your suggestions exciting and highly engaging to encourage them to choose learning over mindless scrolling."
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
    ])
    chain = prompt | llm
    response = chain.invoke({"messages": state["messages"]})
    return {"messages": [AIMessage(content=response.content, name="ContentCurator")]}
