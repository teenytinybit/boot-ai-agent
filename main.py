import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API key for LLM not found")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    res = None
    for _ in range(20):
        res = gen_content(api_key, messages)
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(
                f"Prompt tokens: {res.usage_metadata.prompt_token_count}\nResponse tokens: {res.usage_metadata.candidates_token_count}"
            )

        if res.candidates:
            for c in res.candidates:
                messages.append(c.content)

        fn_res_list = []
        if res.function_calls:
            for fc in res.function_calls:
                fn_res = call_function(fc)
                if not fn_res.parts:
                    raise Exception("Error: no parts in function response")
                if not fn_res.parts[0].function_response or not isinstance(
                    fn_res.parts[0].function_response, types.FunctionResponse
                ):
                    raise Exception(
                        "Error: function response data is empty or wrong type"
                    )
                if not fn_res.parts[0].function_response.response:
                    raise Exception("Error: function response is undefined")

                fn_res_list.append(fn_res.parts[0])
                if args.verbose:
                    print(print(f"-> {fn_res.parts[0].function_response.response}"))

        if fn_res_list:
            messages.append(types.Content(role="user", parts=fn_res_list))
        else:
            print(res.text)
            break

    if not res:
        print("Error: the model did not produce a response")
        exit(1)


def gen_content(api_key, messages):
    client = genai.Client(api_key=api_key)
    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, temperature=0, tools=[available_functions]
        ),
    )
    if res.usage_metadata is None:
        raise RuntimeError("Client metadata access error")
    return res


if __name__ == "__main__":
    main()
