from helpers.llm_helpers import invoke_node
from schema.deformalizer import DeformalizerOutput
from schema.state import AgentState


def deformalizer_node(state: AgentState) -> DeformalizerOutput:
    # Execute the unstructured LLM pipeline
    final_report = invoke_node(
        template_dir="deformalizer",
        original_target_claim=state.get("target_claim", ""),
        verified_subgoals=state.get("verified_subgoals", [])
    )
    
    # Update the LangGraph state
    return {
        "final_report": final_report
    }

