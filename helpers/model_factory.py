import os
import tomllib

from langchain_core.language_models.chat_models import BaseChatModel

# Resolve the absolute path to the config file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(BASE_DIR, "models.toml")

def get_model(model_id: str, **kwargs) -> BaseChatModel:
    """Loads model configuration from models.toml and returns an initialized LangChain ChatModel."""
    if not os.path.exists(CONFIG_PATH):
        raise FileNotFoundError(f"Configuration file not found at {CONFIG_PATH}")
        
    with open(CONFIG_PATH, "rb") as f:
        config = tomllib.load(f)
        
    models_config = config.get("models", {})
    if model_id not in models_config:
        raise ValueError(f"Model ID '{model_id}' not found in models.toml")
        
    model_params = models_config[model_id]
    provider = model_params.get("provider")
    model_name = model_params.get("model")
    
    # Extract provider and model out to pass remaining config as kwargs
    kwargs = {k: v for k, v in model_params.items() if k not in ("provider", "model")} | kwargs

    
    # Initialize the specific LangChain wrapper based on the provider
    if provider == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=model_name, **kwargs)
    
    elif provider == "google_genai":
        from langchain_google_genai import ChatGoogleGenAI
        return ChatGoogleGenAI(model=model_name, **kwargs)
    
    elif provider == "anthropic":
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(model=model_name, **kwargs)
        
    else:
        raise ValueError(f"Unsupported provider '{provider}' for model ID '{model_id}'")
