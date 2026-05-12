from langgraph.graph import StateGraph, END
from schema.state import AgentState

from nodes.deformalizer import deformalizer_node
from nodes.formalizer import formalizer_node
from nodes.orchestrator import orchestrator_node
from nodes.prover import prover_node
from nodes.verifier import verifier_node

workflow = StateGraph(AgentState)

workflow.add_node('Deformalizer', deformalizer_node)
workflow.add_node('Formalizer', formalizer_node)
workflow.add_node('Orchestrator', orchestrator_node)
workflow.add_node('Prover', prover_node)
workflow.add_node('Verifier', verifier_node)

workflow.set_entry_point('Formalizer') # Transition: Prompt
workflow.add_edge('Formalizer', 'Orchestrator') # Transition: Structured Formal Math
workflow.add_edge('Orchestrator', 'Prover') # Transition: DAG
workflow.add_edge('Prover', 'Prover') # Transition: Error: math, timeout, syntax
workflow.add_edge('Prover', 'Verifier') # Transition: No Error - Prover Output / DAG
workflow.add_edge('Verifier', 'Verifier') # Transition: Compile Error, Sorry
workflow.add_edge('Verifier', 'Deformalizer') # Transition: Verified Output
workflow.add_edge('Prover', 'Deformalizer') # Transition: Proved results
workflow.add_edge('Verifier', 'Prover') # Transition: False assumptions / Bad math
workflow.add_edge('Deformalizer', END) # Transition: Report

app = workflow.compile()
