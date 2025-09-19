import asyncio
from dotenv import load_dotenv
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI, OpenAIResponses

load_dotenv()

OPENAI_MODEL = "gpt-4o"
PROMPT = "What is 2 * 3 + 4?"


def multiply(a: float, b: float) -> float:
    return a * b


def add(a: float, b: float) -> float:
    return a + b


async def main():
    openai_llm = OpenAI(model=OPENAI_MODEL)

    agent = FunctionAgent(llm=openai_llm, tools=[multiply, add])
    response = await agent.run(PROMPT)
    print("OpenAI response:", str(response))

    responses_llm = OpenAIResponses(model=OPENAI_MODEL)
    agent = FunctionAgent(llm=responses_llm, tools=[multiply, add])
    response = await agent.run(PROMPT)
    print("OpenAIResponses response:", str(response))


if __name__ == "__main__":
    asyncio.run(main())
