from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os

load_dotenv()

model = os.getenv("MODEL_NAME")
api_key = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(model=model, temperature=0.0, openai_api_key=api_key)

result = llm.invoke("AI를 주제로 한 한국어 하이쿠를 작성하라.")
print(result.content)