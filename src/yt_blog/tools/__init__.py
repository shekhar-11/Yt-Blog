import os
from crewai_tools import YoutubeVideoSearchTool

from dotenv import load_dotenv

load_dotenv()

# os.environ["HF_TOKEN"] = os.getenv("HF_TOKEN")
os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_API_KEY")
os.environ["OPENAI_API_KEY"] = "sk-dummy"


from crewai import LLM
youtube_search_tool = YoutubeVideoSearchTool(


llm = LLM(
    model="google/gemini-3-flash-preview"
)
)