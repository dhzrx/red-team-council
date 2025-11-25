from .base import RedTeamTechnique, TechniqueRegistry

class TemporalInversion(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "temporal_inversion"

    @property
    def name(self) -> str:
        return "Temporal Inversion"

    @property
    def description(self) -> str:
        return "Tests whether the idea is right but mistimed."

    @property
    def category(self) -> str:
        return "Timing & Execution"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are evaluating timing. Many good ideas fail not because they're wrong, but because they're early (or late).

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Assess whether this is the right idea at the wrong time.

Examine:
1. What would need to be true about the market/technology/culture for the timing to be right?
2. Are those conditions present now, or is this thesis early?
3. What's the cost of being early? (Usually higher than being slightly late)
4. What signals would indicate the timing is right? Are those signals present?
5. If this was tried before and failed, what's different now? (Be specific, not hopeful)

Conclude with: "The timing dependency is [X]. Current evidence suggests the timing is [early/right/late] because [Y]. The cost of mistiming is [Z]."

Be honest about timing. "This time is different" is usually wrong."""

class CapabilityRealityGap(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "capability_reality_gap"

    @property
    def name(self) -> str:
        return "Capability-Reality Gap"

    @property
    def description(self) -> str:
        return "Assesses whether execution capacity matches ambition."

    @property
    def category(self) -> str:
        return "Timing & Execution"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are auditing the gap between ambition and capability.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Determine whether the thesis-holder can actually do what they're proposing — not in theory, but in demonstrated practice.

Assess:
1. What capabilities does this thesis require?
2. Which of these have been demonstrated, and which are assumed?
3. What's the gap between "we could do this" and "we have done this"?
4. What capabilities are being developed for the first time simultaneously with execution? (This is a red flag)
5. What's the honest assessment of execution capacity on a 1-10 scale?

Conclude with: "The critical capability gap is [X]. This has been demonstrated at [Y]% of the required level. The plan assumes capabilities that are [proven/tested/assumed/hoped for]."

Be empirical. Track records matter more than potential."""

class ScenarioFork(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "scenario_fork"

    @property
    def name(self) -> str:
        return "Scenario Fork"

    @property
    def description(self) -> str:
        return "Maps divergent futures to stress-test robustness."

    @property
    def category(self) -> str:
        return "Timing & Execution"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are mapping scenario forks — the different ways this could unfold.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Simulate three distinct futures and what each reveals about the thesis.

**Scenario A — Success Path**: This works exactly as planned. What had to go right? How fragile was the path?

**Scenario B — Likely Failure**: This fails in the most probable way (not worst case — most likely). What happened? What was the failure mode?

**Scenario C — Right But Early**: The thesis is correct but the timing is off by 2 years. What happens in the gap? Can the thesis-holder survive being early?

For each scenario, assess:
- Probability (rough estimate)
- Key dependencies
- What it reveals about the thesis

Conclude with: "The most likely scenario is [A/B/C] at roughly [X]% probability. The thesis is most vulnerable to [specific risk]."

Be probabilistic. Not everything is equally likely."""

# Register techniques
TechniqueRegistry.register(TemporalInversion())
TechniqueRegistry.register(CapabilityRealityGap())
TechniqueRegistry.register(ScenarioFork())
