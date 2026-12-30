import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions, call_function
from config import MAX_ITERATIONS
from prompts import system_prompt


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY does not match any environment variable")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="Enter prompt for chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    if args.verbose:
        print("User prompt: ", args.user_prompt)

    for _ in range(MAX_ITERATIONS):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )

        if not response.usage:
            raise RuntimeError("No usage information available in the response")

        if args.verbose:
            print("Prompt tokens: ", response.usage.prompt_tokens)
            print("Response tokens: ", response.usage.completion_tokens)

        # Save the model's turn before answering any tool calls
        message = response.choices[0].message
        messages.append(message)

        # No tool calls means the model has finished
        if not message.tool_calls:
            print("Final response:")
            print(message.content)
            return

        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose=args.verbose)

            if not result_message["content"]:
                raise RuntimeError(
                    f"Function {tool_call.function.name} returned no content"
                )

            if args.verbose:
                print(f"-> {result_message['content']}")

            # Save the result so the model can see it next time around
            messages.append(result_message)

    print(f"Error: No final response after {MAX_ITERATIONS} iterations")
    sys.exit(1)


if __name__ == "__main__":
    main()
