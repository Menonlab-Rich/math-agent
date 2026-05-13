import operator
from typing import Annotated, TypedDict


class Subgoal(TypedDict):
    id: str
    statement: str
    assumed_context: str
    requirements: str
    status: str # e.g., 'pending', 'proved', 'verified', 'failed'
    cas_algebraic_result: str | None
    cas_axiomatic_trace: str | None
    lean_script: str | None

class AgentState(TypedDict):
    # Base input
    informal_concept: str
    
    # Phase 1: Formalizer
    definitions: str
    assumptions: str
    target_claim: str
    
    # Phase 2: Orchestrator
    dag_subgoals: list[Subgoal]
    current_subgoal_index: int
    
    # Phase 3/4 Execution state
    prover_iteration_count: int
    verifier_iteration_count: int
    prover_feedback: str
    verifier_feedback: str
    
    # Final Output
    verified_subgoals: list[Subgoal]
    final_report: str
    
    # Standard LangGraph message append
    messages: Annotated[list[str], operator.add]

