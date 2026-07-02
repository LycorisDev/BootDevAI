import os
import argparse
import sys

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    print("Hello from LyçorisAI!")
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the LLM")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("Key not found")
    
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")
    
    # Get user input
    # Old API:
    """
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    client = genai.Client(api_key = api_key)
    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]
    
    # Generate response
    response = client.models.generate_content(
        model = "gemini-2.5-flash", 
        contents = messages,
        config = types.GenerateContentConfig (
            tools = [available_functions],
            system_instruction = system_prompt,
            temperature = 0,
        )
    )
    
    # Print response
    if response.usage_metadata == None:
        raise RuntimeError("Failed request")
    message = response.choices[0].message
    messages.append(message)
    """
    
    # New API
    for _ in range(20):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")

    print(f"Maximum iterations ({20}) reached")
    sys.exit(1)


def generate_content(client: OpenAI, messages: list, verbose: bool) -> str | None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    if not response.usage:
        raise RuntimeError("API response appears to be malformed")
    
    if verbose:
        print(f"Prompt tokens: {response.usage.prompt_tokens}\nResponse tokens: {response.usage.completion_tokens}")
            
    message = response.choices[0].message
    messages.append(message)
    
    if not message.tool_calls:
        return message.content
    
    for tool_call in message.tool_calls:
        result_message = call_function(tool_call, verbose)
        if not result_message.get("content"):
            raise RuntimeError(f"Empty function response for {tool_call.function.name}")
        if verbose:
            print(f"-> {result_message['content']}")
        messages.append(result_message)

    return None
    
    # Old API
    """        
    if response.function_calls:
        for function_call in response.function_calls:
            # print (f"Calling function: {function_call.name}({function_call.args})")
            
            function_call_result = call_function(function_call, args.verbose)
            
            if not function_call_result.parts:
                raise Exception("Error: .parts list is empty")
            if function_call_result.parts[0].function_response == None:
                raise Exception("Error: function response is None")
            if function_call_result.parts[0].function_response.response == None:
                raise Exception("Error: function result is None")
            
            function_results.append(function_call_result.parts[0])
            
            messages.append(result_message)
            
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
                
    else:
        print(f"Response:\n{response.text}")
    """

if __name__ == "__main__":
    main()
