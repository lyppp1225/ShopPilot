import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ["LLM_BASE_URL"],
    timeout=30.0,
    max_retries=2
)

MODEL = os.environ["LLM_MODEL"]


def chat(messages: list[dict], temperature: float = 0.2) -> str:
    """调用大模型并返回文本回答。"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temperature
    )

    answer = response.choices[0].message.content

    if not answer:
        raise ValueError("模型未返回有效文本")

    return answer