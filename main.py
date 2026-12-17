import requests

from tools import available_tools,tools

MODEL = "qwen3.5:0.8b"
OLLAMA_URL = "http://localhost:11434/api/chat"



def run_agent(user_query):
    messages=[
        {
            "role":"system",
            "content":"You are an order support agent. Never generates answers without having context to it. Use tools when required"

        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    for step in range(5):
        
        resp = requests.post(
            OLLAMA_URL,
            json={
               "model":MODEL,
               "messages":messages,
               "tools":tools,
               "stream":False 
            },
            timeout=120
        )

        resp.raise_for_status()

        result = resp.json()["message"]
        messages.append(result)

        tool_calls = result.get("tool_calls",[])

        if not tool_calls:
            return result
        
        for call in tool_calls:
            name = call["function"]["name"]
            arguments = call["function"]["arguments"]

            if name not in available_tools:
                tool_result = "Tool Not available"
            else:
                try:
                    tool_result = available_tools[name](**arguments)
                except Exception as error:
                    tool_result = f"Tool Execution Failed: {error}"

            messages.append(
                {
                    "role":"tool",
                    "tool_name": name,
                    "content": str(tool_result)
                }
            )

    
    return "Maximum agent steps reached."


ans = run_agent("Hello , get me the order status of ORD101")

print(ans)