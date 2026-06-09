from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

prompt = PromptTemplate.from_template(
    "하이쿠를 작성하세요."
    "topic: {topic}"
    "style: {style}"
)

chain = prompt | llm | StrOutputParser()

result = chain.invoke({"topic": "AI", "style": "한국어 하이쿠   "})
print(result)
