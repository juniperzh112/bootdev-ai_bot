from email import message, parser
import json
import os
import argparse
from urllib import response
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function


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
    for _ in range(20):  
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            temperature=0
        )

        if response.usage is None:
            raise RuntimeError("Response usage is None.")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"\n Prompt tokens: {response.usage.prompt_tokens} \n"
                f"Response tokens: {response.usage.total_tokens}")
        
        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
            #   function_args = json.loads(tool_call.function.arguments or "{}")
                result_message = call_function(tool_call, verbose=args.verbose)
                messages.append(result_message)

                
                if not result_message["content"]:
                    raise RuntimeError(f"Function {tool_call.function.name} returned no content.")

                if args.verbose:
                    print(f"-> {result_message['content']}")

        else:
            print("Response:")
            print(message.content)
            return

    raise RuntimeError("Maximum number of iterations reached without a final response.")
    exit(1)


if __name__ == "__main__":
    main()