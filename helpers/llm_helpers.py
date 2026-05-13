from typing import TypeVar

from model_factory import get_model
from prompt_helpers import generate_messages, render_prompt
from pydantic import BaseModel

T = TypeVar('T', bound=BaseModel)

def invoke_structured_node(
    template_dir: str, 
    schema: type[T], 
    model_id: str = "default", 
    **template_kwargs
) -> T:
    """
    Initializes the specified LLM with structured output, renders prompts, and executes.
    """
    llm = get_model(model_id)
    structured_llm = llm.with_structured_output(schema)
    
    prompt_data = render_prompt(template_dir, **template_kwargs)
    messages = generate_messages(prompt_data)
    
    return structured_llm.invoke(messages)

def invoke_node(
    template_dir: str, 
    model_id: str = "default", 
    **template_kwargs
) -> str:
    """
    Initializes the specified LLM, renders prompts, and executes for standard text output.
    """
    llm = get_model(model_id)
    
    prompt_data = render_prompt(template_dir, **template_kwargs)
    messages = generate_messages(prompt_data)
    
    response = llm.invoke(messages)
    return response.content
