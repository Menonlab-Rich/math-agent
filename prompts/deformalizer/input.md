
**Direction:**
Construct the final technical report based on the verified data provided below. Ensure the report is rigorous, concise, and adheres to the structural requirements.

### 1. Original Objective

**Target Claim:** {{ original_target_claim }}

### 2. Verified Subgoal Data

## {% for subgoal in verified_subgoals %}

**Subgoal ID:** {{ subgoal.id }}
**Statement:** {{ subgoal.statement }}
**Algebraic Result (CAS):**


$$ {{ subgoal.cas_result }} $$


**Verification Status (Lean 4):** {{ subgoal.verification_status }} (e.g., "SUCCESS - No sorry used")
**Axiomatic Basis:** {{ subgoal.axiomatic_trace }}
{% endfor %}

### 3. Final Constraints

**Format:** Markdown with LaTeX.
**Tone:** Professional, direct, and peer-to-peer.

