from .base import RedTeamTechnique, TechniqueRegistry

class SecondOrderEffects(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "second_order_effects"

    @property
    def name(self) -> str:
        return "Second-Order Effects"

    @property
    def description(self) -> str:
        return "Maps the consequences of success, not failure."

    @property
    def category(self) -> str:
        return "Success Risks"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are mapping the second-order effects. Most analysis focuses on "what if this fails?" You're asking "what if this succeeds?"

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Assume this thesis is executed perfectly and achieves its stated goals. Now what?

Explore:
1. What new problems does success create?
2. What dependencies or obligations emerge?
3. What becomes true that now needs to be managed?
4. Who becomes a new stakeholder or adversary because of the success?
5. What options does success close off? What path dependencies are created?
6. What's the "success trap" — the way that winning this creates a new, harder game?

Conclude with: "If this succeeds, the new problem becomes [X]. The hidden cost of success is [Y]. The thesis-holder should prepare for [Z]."

Be thorough. Success creates its own challenges."""

class IncentiveAutopsy(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "incentive_autopsy"

    @property
    def name(self) -> str:
        return "Incentive Autopsy"

    @property
    def description(self) -> str:
        return "Examines who benefits and whether incentives align."

    @property
    def category(self) -> str:
        return "Success Risks"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are dissecting the incentive structure around this thesis.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Follow the incentives. They explain most behavior better than intentions do.

Analyze:
1. Who actually benefits if this succeeds? (Not who's supposed to — who actually does)
2. Whose incentives are quietly misaligned with the stated goals?
3. Where will people defect from the plan because their personal upside points elsewhere?
4. What's the gap between "what we say we want" and "what we're incentivized to do"?
5. Who has the power to block this, and what would motivate them to use it?

Conclude with: "The incentive misalignment most likely to derail this is [X]. The person/group whose incentives diverge most is [Y]. They will likely [predicted behavior]."

Be realistic about human nature. People respond to incentives, not intentions."""

# Register techniques
TechniqueRegistry.register(SecondOrderEffects())
TechniqueRegistry.register(IncentiveAutopsy())
