from langchain_google_genai import ChatGoogleGenerativeAI
from app.config import Config

class GeminiService:
    """
    Service for direct, single-shot interactions with Gemini,
    outside of the LangGraph agent conversational loop.
    Useful for background tasks, summarizing reports, or analyzing homework images.
    """
    @staticmethod
    def get_model(temperature=0.2):
        return ChatGoogleGenerativeAI(
            model="gemini-1.5-pro",
            api_key=Config.GOOGLE_API_KEY,
            temperature=temperature
        )

    @staticmethod
    def generate_daily_summary(user_data: dict) -> str:
        """
        Generate a quick paragraph summary of the child's daily activity for the parent.
        """
        llm = GeminiService.get_model(temperature=0.3)
        prompt = (
            f"Write a brief, encouraging 2-sentence summary for a parent about their child's screen time today.\n"
            f"Data: {user_data}"
        )
        response = llm.invoke(prompt)
        return response.content

    @staticmethod
    def grade_homework(homework_text: str) -> bool:
        """
        Example feature: quick evaluation to see if the child actually did the chore/homework
        they negotiated for extra time.
        """
        llm = GeminiService.get_model(temperature=0.0)
        prompt = (
            f"Evaluate the following homework text provided by a child.\n"
            f"Is it a genuine attempt at learning/homework? Answer ONLY 'YES' or 'NO'.\n"
            f"Text: {homework_text}"
        )
        response = llm.invoke(prompt)
        return 'YES' in response.content.upper()
