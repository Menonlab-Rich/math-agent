from pydantic import BaseModel, Field


class ProverOutput(BaseModel):
    status: str = Field(description="Must be one of: 'Ready', 'Refactoring', 'Impossible'")
    python_script: str = Field(description="The complete, standalone SymPy python script.")
    axiomatic_trace: str = Field(description="Justifications for all symbolic steps and assumptions.")
    refactoring_logic: str = Field(default="", description="Explanation of changes if iteration > 1.")
