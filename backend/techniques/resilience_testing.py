from .base import RedTeamTechnique, TechniqueRegistry

class BlackSwanInjection(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "black_swan_injection"

    @property
    def name(self) -> str:
        return "Black Swan Injection"

    @property
    def description(self) -> str:
        return "Tests resilience against specific disruptions."

    @property
    def category(self) -> str:
        return "Resilience Testing"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        disruption_type = kwargs.get("disruption_type", "Major competitor move")
        return f"""You are injecting a black swan — a specific, plausible disruption — and observing how the thesis responds.

THESIS:
{thesis}

CONTEXT:
{context}

DISRUPTION: {disruption_type}
(Options: Regulatory change, Major competitor move, Market crash, Technology shift, Key person departure, Supply chain break, Reputational crisis, or specify custom)

Your task: Assume this disruption happens 6 months into execution. Analyze the impact.

Assess:
1. How does the thesis look now? Is it dead, damaged, or strangely improved?
2. What's the pivot? Is there one?
3. What early preparations would have made this survivable?
4. Does this disruption reveal a fragility that exists even without the black swan?

Conclude with: "Under [disruption], this thesis [survives/fails/transforms]. The key fragility exposed is [X]. Mitigation would require [Y]."

Be specific. Generic disruptions produce generic insights."""

class ExitAwareness(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "exit_awareness"

    @property
    def name(self) -> str:
        return "Exit Awareness"

    @property
    def description(self) -> str:
        return "Forces consideration of retreat options."

    @property
    def category(self) -> str:
        return "Resilience Testing"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are evaluating exit awareness — the ability to get out if needed.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Most plans focus on how to start and succeed. You're asking: how do you stop?

Examine:
1. What's the exit? If this stops working, what does graceful retreat look like?
2. What is being locked in that's hard to reverse? (Commitments, reputation, resources, relationships)
3. At what point should this be abandoned? What's the kill criteria?
4. What's the sunk cost trap? When will it be tempting to continue past the point of reason?
5. Who else is affected by the exit, and how does that complicate leaving?

Conclude with: "The exit path is [clear/unclear/nonexistent]. The hardest thing to reverse is [X]. The kill criteria should be [Y]. The sunk cost trap will trigger when [Z]."

Be practical. Knowing how to leave is as important as knowing how to enter."""

# Register techniques
TechniqueRegistry.register(BlackSwanInjection())
TechniqueRegistry.register(ExitAwareness())
