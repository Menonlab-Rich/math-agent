from helpers.llm_helpers import invoke_structured_node
from schema.formalizer import FormalizerOutput, FormalizerReturn
from schema.state import AgentState


def formalizer_node(state: AgentState) -> FormalizerReturn:
    # Execute the unstructured LLM pipeline
    return invoke_structured_node(
        schema=FormalizerOutput,
        template_dir="formalizer",
        concept=state.get("informal_concept", ""),
    ).model_dump()
    


