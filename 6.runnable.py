from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("MODEL_NAME")
llm = ChatOpenAI(api_key=api_key, model=model, temperature=0.2)

# 프롬프트1
base_prompt = PromptTemplate.from_template(
    "AI 를 주제로 하이쿠를 작성해줘."
)
# 프롬프트2 (syle)
style_prompt2 = PromptTemplate.from_template(
    "3행으로 구성해줘."
)

prompt3 = PromptTemplate.from_template(
    "{base}\n{style}"
)

resultPrompt = prompt3.format(base=base_prompt, style=style_prompt2)

# 문자열은 LCELL에서 RunnableLambda로 감싸줘야 한다.
chain = RunnableLambda(lambda _:  resultPrompt) | llm | StrOutputParser()
result2 = chain.invoke({})
print(result2)
