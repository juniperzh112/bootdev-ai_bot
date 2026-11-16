from email import parser
import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

def main():
    load_dotenv()

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is not set in the environment variables.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0
    )

    if response.usage is None:
        raise RuntimeError("Response usage is None.")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"\n Prompt tokens: {response.usage.prompt_tokens} \n"
              f"Response tokens: {response.usage.total_tokens}")
    
    
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()