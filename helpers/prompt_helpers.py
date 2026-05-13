import os

from google.genai.types import File
from jinja2 import Environment, FileSystemLoader
from langchain_core.language_models import LanguageModelInput
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel

# Resolve the absolute path to the 'prompts' directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROMPTS_DIR = os.path.join(BASE_DIR, "prompts")

# Initialize the Jinja environment
env = Environment(
    loader=FileSystemLoader(PROMPTS_DIR), trim_blocks=True, lstrip_blocks=True
)

class Prompt(BaseModel):
    system: str
    user: str

def render_prompt(template_dir: str, **kwargs) -> Prompt:
    """Loads system.md and input.md from a directory and renders them."""
    # Load the specific system and input templates for the node
    system_template = env.get_template(f"{template_dir}/system.md")
    user_template = env.get_template(f"{template_dir}/input.md")
    
    # Render both with the provided keyword arguments
    system_content = system_template.render(**kwargs).strip()
    user_content = user_template.render(**kwargs).strip()
    
    return Prompt(system=system_content, user=user_content)

def generate_messages(prompt: Prompt, files: list[File] | None = None) -> LanguageModelInput: 
    if not files:
        files = []
    messages = []
    
    if prompt.system != "":
        messages.append(SystemMessage(prompt.system))

    content = [{"type": "text", "text": prompt.user}]
    
    # Add the media blocks for each uploaded file
    for file in files:
        content.append({
            "type": "media",
            "file_uri": file.uri or "",
            "mime_type": file.mime_type or "",
        })

    messages.append(HumanMessage(content))

    return messages
