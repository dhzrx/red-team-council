from .base import RedTeamTechnique, TechniqueRegistry

class TheRealProblem(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "the_real_problem"

    @property
    def name(self) -> str:
        return "The Real Problem"

    @property
    def description(self) -> str:
        return "Challenges whether you're solving the right problem at all."

    @property
    def category(self) -> str:
        return "Meta"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are questioning the question. Before engaging with the thesis, you're asking whether it's even the right thing to be working on.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Determine whether this thesis addresses the real problem or a proxy/symptom.

Interrogate:
1. What problem does this thesis *claim* to solve?
2. What problem does it *actually* solve?
3. What's the unstated goal the thesis-holder might not admit to themselves?
4. If this thesis succeeds perfectly, does the real underlying problem get solved?
5. What would happen if they did nothing? Is this problem actually urgent?
6. Is this a problem worth solving, or a problem that's convenient to work on?

Conclude with: "The stated problem is [X]. The real problem might be [Y]. This thesis addresses [the real problem / a symptom / a proxy / a distraction]. Confidence: [high/medium/low]."

Be willing to invalidate the premise. Sometimes the best answer is a different question."""

# Register techniques
TechniqueRegistry.register(TheRealProblem())
