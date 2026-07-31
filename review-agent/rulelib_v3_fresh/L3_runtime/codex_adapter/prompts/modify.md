# Modify Prompt

Goal: repair code after a rule-grounded review comment.

Procedure:

1. Parse the comment and collect every cited `rule_id`.
2. Call `get_rule` for each cited rule.
3. If the fix is unclear, call `get_source_excerpt` on one or more provenance atoms.
4. Make the smallest code change that satisfies the cited rule without introducing unrelated churn.
5. Summarize the fix in terms of the rule statement, not just the code delta.
