from typing import TypedDict

from pydantic import BaseModel, Field


class FormalizerOutput(BaseModel):
    definitions: str = Field(description="Rigorous mathematical definitions of variables.")
    assumptions: str = Field(description="Explicit statistical or physical assumptions.")
    target_claim: str = Field(description="A concise, formal statement of the derivations or proofs requested.")

class FormalizerReturn(TypedDict):
    definitions: str
    assumptions: str
    target_claim: str
