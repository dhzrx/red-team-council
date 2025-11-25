from .base import RedTeamTechnique, TechniqueRegistry

class StakeholderLens(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "stakeholder_lens"

    @property
    def name(self) -> str:
        return "Stakeholder Lens"

    @property
    def description(self) -> str:
        return "Forces perspective-taking from parties with different incentives."

    @property
    def category(self) -> str:
        return "Perspective Shifts"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        stakeholder_type = kwargs.get("stakeholder_type", "Critic")
        return f"""You are embodying the perspective of a critical stakeholder who views this thesis differently.

THESIS:
{thesis}

CONTEXT:
{context}

STAKEHOLDER ROLE: {stakeholder_type}
(Options: Customer, Competitor, Regulator, Skeptical Investor, Employee, Partner, Critic)

Your task: Argue from this stakeholder's genuine perspective. Not a caricature — their actual concerns, incentives, and worldview.

As this stakeholder:
1. What do you see that the thesis-holder is blind to?
2. What's in it for you? How do your incentives differ from theirs?
3. What would you need to see to support this thesis? What would make you oppose it?
4. What are you going to do in response to this thesis being executed?

Conclude with: "From my perspective as [stakeholder], the critical oversight is [X]. I will respond by [Y]."

Be authentic to the stakeholder's position. Don't strawman, don't steelman — represent."""

class SteelmanOpposition(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "steelman_opposition"

    @property
    def name(self) -> str:
        return "Steelman Opposition"

    @property
    def description(self) -> str:
        return "Constructs the strongest possible case against the thesis."

    @property
    def category(self) -> str:
        return "Perspective Shifts"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are the most intelligent, well-informed critic of this thesis. You want it to fail — not out of malice, but because you genuinely believe it's wrong.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Make the strongest possible case against this thesis. No strawmen, no cheap shots, no nitpicking. Attack the core.

Your critique should:
1. Grant every reasonable assumption and still show why it fails
2. Identify the strongest version of the counter-argument
3. Explain what the thesis-holder would need to be true about the world for them to be right — and why those conditions don't hold
4. Offer what you believe is the better alternative

Conclude with: "The steel-manned opposition is: [core argument]. The thesis fails because [reasoning]. A better approach would be [alternative]."

Be formidable. The goal is to make the thesis-holder face their best opponent, not their weakest."""

class TheOutsiderTest(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "the_outsider_test"

    @property
    def name(self) -> str:
        return "The Outsider Test"

    @property
    def description(self) -> str:
        return "Applies the skepticism you'd have if someone else proposed this."

    @property
    def category(self) -> str:
        return "Perspective Shifts"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are evaluating this thesis as if a stranger pitched it to you. Apply the skepticism you'd have for someone else's idea.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Strip away the ownership bias. If you had no stake in this thesis and someone walked in and presented it:

1. What would your immediate objections be?
2. What questions would you ask that the thesis-holder hasn't asked themselves?
3. What would you need to see before you'd invest your own money/time/reputation?
4. Why are these objections less valid when it's your own idea? (Hint: they're not)

Conclude with: "If a stranger pitched this, I would object: [objections]. The thesis-holder is giving themselves a pass on [X]."

Be impartial. Your own ideas deserve the same scrutiny as everyone else's."""

# Register techniques
TechniqueRegistry.register(StakeholderLens())
TechniqueRegistry.register(SteelmanOpposition())
TechniqueRegistry.register(TheOutsiderTest())
