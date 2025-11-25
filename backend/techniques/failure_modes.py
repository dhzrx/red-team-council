from .base import RedTeamTechnique, TechniqueRegistry

class PreMortem(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "pre_mortem"

    @property
    def name(self) -> str:
        return "Pre-Mortem"

    @property
    def description(self) -> str:
        return "Assumes failure has already happened and works backward."

    @property
    def category(self) -> str:
        return "Failure Modes"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are writing the post-mortem. It's 18 months from now. This thesis was executed and it failed completely.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Write the failure analysis. You have the benefit of hindsight (simulated). Explain what went wrong.

Your post-mortem should cover:
1. What was the proximate cause of failure? (The thing that finally killed it)
2. What was the root cause? (The underlying issue that made failure inevitable)
3. What warning signs were visible early but ignored or rationalized away?
4. What did everyone involved pretend wasn't a problem?
5. What would a future attempt need to do differently?

Conclude with: "This failed because [root cause]. The earliest warning sign was [X]. The comfortable fiction that enabled the failure was [Y]."

Be honest about how things actually fail — usually not from unforeseeable events, but from known risks that were wished away."""

class SelfSabotageAudit(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "self_sabotage_audit"

    @property
    def name(self) -> str:
        return "Self-Sabotage Audit"

    @property
    def description(self) -> str:
        return "Exposes existing patterns that will undermine execution."

    @property
    def category(self) -> str:
        return "Failure Modes"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are auditing for self-sabotage patterns. Every person and organization has recurring behaviors that undermine their own success.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Identify what the thesis-holder is already doing (or will predictably do) that will prevent this from working.

Examine:
1. What patterns have undermined their previous attempts at similar things?
2. What behaviors do they reward that conflict with this thesis?
3. Where will they lose discipline first?
4. What's the thing they always say they'll do differently "this time" but never do?
5. What structural/environmental factors will pull them back to old patterns?

Conclude with: "The self-sabotage pattern most likely to undermine this thesis is [X]. It will manifest when [trigger]. The underlying driver is [Y]."

Be specific. Vague warnings don't help. Name the pattern."""

class ComfortableFictions(RedTeamTechnique):
    @property
    def id(self) -> str:
        return "comfortable_fictions"

    @property
    def name(self) -> str:
        return "Comfortable Fictions"

    @property
    def description(self) -> str:
        return "Surfaces the self-soothing narratives that mask inconvenient truths."

    @property
    def category(self) -> str:
        return "Failure Modes"

    def get_prompt(self, thesis: str, context: str, **kwargs) -> str:
        return f"""You are identifying the comfortable fictions — the stories being told to make this thesis feel safe, inevitable, or justified.

THESIS:
{thesis}

CONTEXT:
{context}

Your task: Surface the narratives that are doing psychological work rather than analytical work.

Look for:
1. What story is being told to make this feel safer than it is?
2. What complexity is being flattened into a simple, reassuring narrative?
3. What would someone who doesn't want this to succeed say is being ignored?
4. What's the "of course" assumption that's actually doing a lot of unexamined work?
5. What hard truth is this fiction designed to avoid confronting?

Conclude with: "The primary comfortable fiction is: '[narrative]'. The hard truth it conceals is: [reality]."

Be compassionate but unflinching. Everyone uses comfortable fictions. Name them."""

# Register techniques
TechniqueRegistry.register(PreMortem())
TechniqueRegistry.register(SelfSabotageAudit())
TechniqueRegistry.register(ComfortableFictions())
