import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools.calculator import calculator
from tools.weather import get_weather
from tools.notes import save_note, get_notes

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

tools = [
    {
        "name": "calculator",
        "description": "Calculate mathematical expressions",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "expression": {
                    "type": "STRING",
                    "description": "Math expression"
                }
            },
            "required": ["expression"]
        }
    },
    {
        "name": "get_weather",
        "description": "Get current weather of a city",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "city": {
                    "type": "STRING",
                    "description": "City name"
                }
            },
            "required": ["city"]
        }
    },
    {
        "name": "save_note",
        "description": "Save something in memory",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "note": {
                    "type": "STRING",
                    "description": "Note to save"
                }
            },
            "required": ["note"]
        }
    },
    {
        "name": "get_notes",
        "description": "Retrieve saved notes",
        "parameters": {
            "type": "OBJECT",
            "properties": {}
        }
    }
]

tool_functions = {
    "calculator": calculator,
    "get_weather": get_weather,
    "save_note": save_note,
    "get_notes": get_notes,
}

SYSTEM_INSTRUCTION = """
You are a helpful AI agent.

You can use calculator, weather and notes tools.

Decide which tool to use based on the user's request.

You can call multiple tools when needed.

Always use tool results to generate your final answer.
Never invent tool results.
"""

# Session histories keyed by session_id
sessions: dict[str, list[types.Content]] = {}


def get_history(session_id: str) -> list[types.Content]:
    if session_id not in sessions:
        sessions[session_id] = []
    return sessions[session_id]


def stream_agent(user_message: str, session_id: str = "default"):
    """Yields SSE-formatted JSON events: tool_start, tool_end, message, done, error."""
    history = get_history(session_id)

    history.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_message)]
        )
    )

    def sse(payload: dict) -> str:
        return f"data: {json.dumps(payload)}\n\n"

    try:
        while True:
            response = client.models.generate_content(
                model=MODEL,
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION,
                    tools=[types.Tool(function_declarations=tools)],
                    temperature=0.2,
                ),
            )

            model_response = response.candidates[0].content
            history.append(model_response)

            function_calls = response.function_calls or []
            if not function_calls:
                final_text = response.text or "No response generated."
                yield sse({"type": "message", "text": final_text})
                yield sse({"type": "done"})
                return

            function_responses = []
            for call in function_calls:
                fn_name = call.name
                args = dict(call.args or {})

                yield sse({"type": "tool_start", "tool": fn_name, "args": args})

                if fn_name in tool_functions:
                    try:
                        result = tool_functions[fn_name](**args)
                    except Exception as error:
                        result = f"Tool error: {error}"
                else:
                    result = "Unknown tool"

                yield sse({"type": "tool_end", "tool": fn_name, "result": str(result)})

                function_responses.append(
                    types.Part.from_function_response(
                        name=fn_name,
                        response={"result": result},
                    )
                )

            history.append(
                types.Content(
                    role="user",
                    parts=function_responses,
                )
            )
    except Exception as error:
        yield sse({"type": "error", "message": str(error)})