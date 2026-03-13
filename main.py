import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt


def loader():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    return client


def main(client, args):
    messages = [
        types.Content(role="user",
                      parts=[types.Part(text=args.user_prompt)]
                      )
    ]
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0),
    )

    if args.verbose:
        usage_metadata = response.usage_metadata
            
        prompt_token_count = usage_metadata.prompt_token_count if usage_metadata else "Error"
        candidates_token_count = usage_metadata.candidates_token_count if usage_metadata else "Error"

        print(f"Prompt tokens: {prompt_token_count} Response tokens: {candidates_token_count}. User prompt:{messages}")

    print(response.text)


if __name__ == "__main__":
    client = loader()
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action='store_true', help="Enable verbose output")
    args = parser.parse_args()

    main(client, args)
