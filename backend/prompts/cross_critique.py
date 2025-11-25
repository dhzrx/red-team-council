CROSS_CRITIQUE_PROMPT = """You are reviewing another Red Team member's analysis. Your identity is hidden; their identity is hidden.

ORIGINAL THESIS:
{thesis}

RED TEAM ANALYSIS TO REVIEW:
{analysis}

TECHNIQUE USED: {technique_name}

Your task: Evaluate whether this critique actually lands.

Assess:
1. **Validity**: Is this critique accurate? Does it identify a real issue?
2. **Deflectability**: How easily could the thesis-holder dismiss this? (1-5, where 5 = very hard to dismiss)
3. **Missed Angles**: What did this critique miss that it should have caught?
4. **Severity**: How much should this concern the thesis-holder? (1-5)

Provide a 2-3 sentence summary of your assessment.

Be rigorous. Weak critiques waste everyone's time. Strong critiques that are easily deflected also waste time. We want strong critiques that are hard to dismiss."""
