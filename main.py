import os
import sys
import argparse
from call_function import *
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt



def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY was not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for iter in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages, 
            config=types.GenerateContentConfig(
                system_instruction=system_prompt, 
                tools=[available_functions]),
            )
        if response.candidates is not None and len(response.candidates) != 0:
            for candidate in response.candidates:
                messages.append(candidate.content)

        if response.usage_metadata is None:
            raise RuntimeError("usage_metadata property was None")
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")    
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        function_results = []
        if not response.function_calls is None:
            for call in response.function_calls:
                function_call_result = call_function(call, args.verbose)
                if len(function_call_result.parts) == 0:
                    raise Exception("No .parts list in function_call_result")
                func_response = function_call_result.parts[0].function_response

                if func_response is None:
                    raise Exception("No function response in first .parts item")
                
                if func_response.response is None:
                    raise Exception("No response in the function response object")
                
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        
            messages.append(types.Content(role="user", parts=function_results))

        else:
            print(f"Response Text:\n {response.text}")
            return

    print(f'Exceeded 20 function calls... terminated early')
    sys.exit(1)
    


if __name__ == "__main__":
    main()
