**Direction:**
You are on **Iteration {{ iteration_count }}** of the formal verification step. Use the verified CAS output and the axiomatic trace to construct or refine your Lean 4 proof.

### 1. Target Subgoal Context

**ID:** {{ subgoal_id }}
**Statement:** {{ statement }}
**Context:** {{ assumed_context }}

### 2. Phase 3 (CAS) Output

**Algebraic Result:** {{ cas_algebraic_result }}
**Axiomatic Trace:**
{{ cas_axiomatic_trace }}
*(Note: You must encode these trace assumptions as formal hypotheses in your Lean theorem).*

### 3. Iteration History

{% if iteration_count > 1 %}
**Previous Lean Script:**

```lean
{{ previous_lean_script }}

```

**Lean Compiler Error Trace:**

```text
{{ compiler_error_trace }}

```

**Instruction:** Resolve the compiler errors. Pay close attention to context goals and mismatched types.
{% else %}
*This is the first attempt. Formulate the initial theorem statement and proof script.*
{% endif %}

