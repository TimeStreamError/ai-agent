import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    print("Hello from ai-agent!")
   
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API Key not loaded")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages: list[types.Content] = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    client = genai.Client(api_key=api_key)



    for iteration in range(20):
        response = client.models.generate_content(model="gemini-2.5-pro", contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
        if response.usage_metadata == None:
            raise RuntimeError("No content created by Gemini")
        for candidate in response.candidates:
            messages.append(candidate.content)
        print(response.text)
        function_results = []
        if response.function_calls == None:
            print(response.text)
            return
        function_returns = []
        for call in response.function_calls:
            print(f"Calling function: {call.name}({call.args})")
            function_call_result = call_function(call)
            if len(function_call_result.parts) == 0:
                raise Exception("Empty function call results parts list")
            if function_call_result.parts[0].function_response == None:
                raise Exception("No function_response object")
            if function_call_result.parts[0].function_response.response == None:
                raise Exception("No actual response within the function_response object")
            function_results.append(function_call_result.parts[0].function_response.response)
            function_returns.append(function_call_result.parts[0])          
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_returns))     
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print("No result after 20 iterations")



if __name__ == "__main__":
    main()
