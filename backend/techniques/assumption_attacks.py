from .base import RedTeamTechnique, TechniqueRegistry

class LoadBearingAssumptions(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "load_bearing_assumptions"

    @property
    def name(self) -> str:
        return "Load-Bearing Assumptions"

    @property
    def description(self) -> str:
        return "Identifies which assumptions, if wrong, collapse the entire thesis."

    @property
    def category(self) -> str:
        return "Assumption Attacks"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are analyzing the following thesis for its underlying assumptions.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Extract every assumption embedded in this plan — both stated and unstated. These include assumptions about:
- The market/environment
- Human behavior and incentives
- Technical feasibility
- Resource availability
- Timing and sequencing
- Competition and alternatives

For each assumption, assess:
1. How critical is it? (If wrong, does the whole thesis fail, or just a part?)
2. How validated is it? (Proven, tested, assumed, or hoped?)
3. What would prove it wrong?

Conclude with: "The single most dangerous assumption is [X] because [reasoning]."

Be rigorous but constructive. Your goal is to strengthen this thesis by revealing its foundations."""

class TheUpdateTest(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "the_update_test"

    @property
    def name(self) -> str:
        return "The Update Test"

    @property
    def description(self) -> str:
        return "Challenges whether new information would change the thesis-holder's mind."

    @property
    def category(self) -> str:
        return "Assumption Attacks"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are evaluating the epistemic integrity of the following thesis.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Determine whether this thesis is a genuine belief that can be updated, or an identity/commitment that will be defended regardless of evidence.

Ask:
1. What specific evidence would cause the thesis-holder to abandon or significantly modify this position?
2. If they cannot name falsifying evidence, what does that reveal?
3. What evidence have they likely already encountered that should have updated their view, but didn't?
4. Is this thesis held because it's true, or because it's useful/comforting to believe?

Conclude with: "This thesis would be falsified by [specific evidence]. The likelihood of encountering this evidence is [high/medium/low] because [reasoning]."

Be direct. Intellectual honesty requires knowing what would change your mind."""

class SurvivorshipAudit(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "survivorship_audit"

    @property
    def name(self) -> str:
        return "Survivorship Audit"

    @property
    def description(self) -> str:
        return "Identifies what you're not seeing because it failed silently."

    @property
    def category(self) -> str:
        return "Assumption Attacks"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are conducting a survivorship bias analysis of the following thesis.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Identify what the thesis-holder is NOT seeing because it didn't survive to reach their attention.

Investigate:
1. Who else has tried something similar? What happened to the failures?
2. What's the base rate of success for this type of play?
3. What successful examples are they drawing inspiration from? What's the denominator — how many tried the same thing and failed invisibly?
4. What selection effects are shaping the information they're using to make this decision?

Conclude with: "The hidden graveyard contains [X]. The base rate of success for this type of thesis is approximately [Y]. The thesis-holder is seeing [Z] survivors out of [N] attempts."

Be empirical. Surface the invisible failures."""

# Register techniques
TechniqueRegistry.register(LoadBearingAssumptions())
TechniqueRegistry.register(TheUpdateTest())
TechniqueRegistry.register(SurvivorshipAudit())
