import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI


def main():
    print("Hello from ai-project!")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt",type=str, help="User prompt")
args = parser.parse_args()
load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key == None:
    raise RuntimeError("API Key not found. Please check your code.")


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

messages = [
    {"role": "user", "content": args.user_prompt},
]

response = client.chat.completions.create(
    model="openrouter/free",
    messages = messages,
)


prompt_tokens = response.usage.prompt_tokens
completion_tokens = response.usage.completion_tokens
if response.usage == None:
    raise RuntimeError("API Request Failed. Please try again.")
else:
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {completion_tokens}")

print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
