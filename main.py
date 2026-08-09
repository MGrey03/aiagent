# main.py

import argparse
import os
import json
import sys

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from functions.call_function import available_functions, call_function


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the LLM")
    #args = parser.parse_args()
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    for i in range(20):

#        print(f"Iteration {i+1}:")

        response = client.chat.completions.create(
            model="openrouter/free",
#        model="openai/gpt-3.5-turbo", 
#        model="meta-llama/Llama-3-8b-instruct",
            messages=messages,
            temperature=0.0,
            tools=available_functions,
    )
        #messages=[{"role": "user", "content": args.user_prompt}],
    #)
    
        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            for tool_call in message.tool_calls:
#            function_args = json.loads(tool_call.function.arguments or "{}")
#            print(f"Calling function: {tool_call.function.name}({function_args})")
                result_message = call_function(tool_call, verbose=args.verbose)
                if not result_message["content"]:
                    raise RuntimeError(f"Function {tool_call.function.name} returned no content")
                if args.verbose:
                    print(f"-> {result_message['content']}")
            messages.append(result_message)    
        else:
            print(message.content)
            break

            
        if not response.usage:
            raise RuntimeError("API response appears to be malformed")

        if args.verbose:
            print("User prompt: ", args.user_prompt)
            print("Prompt tokens:", response.usage.prompt_tokens)
            print("Response tokens:", response.usage.completion_tokens)
            print("Response:")

    else:
        print("AI Agent has failed to provide a final answer after 20 iterations. Please try again with a different prompt.")
        sys.exit(1)

#    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
