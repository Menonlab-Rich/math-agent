
**Direction:**
You are on **Iteration {{ iteration_count }}** for this subgoal. Review the history and the target subgoal to provide the next execution candidate.

### 1. Target Subgoal

**ID:** {{ subgoal_id }}
**Statement:** {{ statement }}
**Context:** {{ assumed_context }}
**Requirements:** {{ requirements }}

### 2. Iteration History

{% if iteration_count > 1 %}
**Previous Script:**

```python
{{ previous_script }}

```

**Previous Output/Error:**

```text
{{ previous_output }}

```

**Failure Analysis:**
{{ execution_feedback }} (e.g., "Process timed out after 30s" or "RecursionError in simplify")
{% else %}
*This is the first attempt. No previous history.*
{% endif %}

