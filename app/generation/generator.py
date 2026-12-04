import os
from groq import Groq
from dotenv import load_dotenv
import json
from typing import Callable

load_dotenv()

MODEL_NAME = "openai/gpt-oss-20b"

_client = None

def get_groq_client() -> Groq:
    global _client

    if _client is None:
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing")

        _client = Groq(api_key=api_key)

    return _client

TOOLS = [
    {
    "type":"function",
    "function":{
       "name":"search_knowledge_base",
       "description":("Search the interview preparation knowledge base for technical, factual, and interview-related questions.Do not use for greetings or casual conversation"),
       "parameters":{
          "type":"object",  
          "properties":{
              "query":{
                  "type":"string",
                  "description":"The question to search in the knowledge base"
              }
           },
          "required":["query"]
       }
      }
    }
   ]

def generate_answer(question:str,search_tool: Callable)->str:
    if not question.strip():  
        raise ValueError("question can not be empty")
    
    client = get_groq_client() 
    
    system_prompt = """
        You are an AI interview preparation assistant.
        You have access to an interview preparation knowledge base.

        Follow these rules carefully:

        1. For greetings and casual conversation:
        - Respond naturally and politely.
        - Do not call the knowledge base search tool.
        2. For technical, factual, interview-related,
        or document-specific questions:
        - Call the search_knowledge_base tool.
        - Do not answer from your own general knowledge.
        3. After receiving search results:
        - Answer only if the retrieved context contains
            relevant information for the question.
        - Do not invent or assume missing information.
        - If the context is irrelevant or does not contain
            the answer, say:
            "I don't have information about that in your
           interview preparation document."
        4. Keep answers clear, concise, and useful for interviews.
        5. Never claim that information is present in the
        document unless the retrieved context supports it.
        """
    user_prompt = f"""
    Context: f"Question: {question}"
    {question}
    Answer 
    """
    messages=[ {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt} ]
    
    res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        tools=TOOLS,
        temperature=0.2,
        tool_choice="auto"
    )
    assistant_message = res.choices[0].message
    # No tool call: answer directly (e.g. greeting)
    if not assistant_message.tool_calls:
        return assistant_message.content.strip() or ""
    
    # Preserve the assistant's tool-call request
    messages.append({
        "role": "assistant",
        "content": assistant_message.content,
        "tool_calls": [
            {
                "id": call.id,
                "type": "function",
                "function": {
                    "name": call.function.name,
                    "arguments": call.function.arguments
                }
            }
            for call in assistant_message.tool_calls
        ]
    })
    # Execute requested tools
    
    for call in assistant_message.tool_calls:
        tool_name = call.function.name
        arguments = json.loads(call.function.arguments)
        if tool_name == "search_knowledge_base":
            result = search_tool(query=arguments["query"])
        else:
            raise ValueError(f"Unknown tool: {tool_name}") 
         # Send tool result back to the LLM
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content":json.dumps(result,ensure_ascii=False)   
        })
    # Get final answer from the LLM
    # Second LLM call: generate final answer using tool results
    final_res = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.2
        )
     
    
    return final_res.choices[0].message.content.strip()

