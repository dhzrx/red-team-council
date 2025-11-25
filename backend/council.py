import asyncio
import os
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
import random
from openai import AsyncOpenAI

from config import RED_TEAM_MODELS, CHAIRMAN_MODEL, DEFAULT_TECHNIQUES, ASSIGNMENT_STRATEGY, OPENROUTER_API_KEY
from techniques import TechniqueRegistry, RedTeamTechnique
from prompts.synthesis import SYNTHESIS_PROMPT
from prompts.cross_critique import CROSS_CRITIQUE_PROMPT

class LLMClient:
    def __init__(self):
        self.client = AsyncOpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=OPENROUTER_API_KEY,
        )
        
    async def generate(self, model: str, prompt: str, system_prompt: str = "") -> str:
        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                extra_headers={
                    "HTTP-Referer": "http://localhost:5173", # Optional, for including your app on openrouter.ai rankings.
                    "X-Title": "Red Team Council", # Optional. Shows in rankings on openrouter.ai.
                }
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error calling {model}: {e}")
            return f"[Error generating response from {model}: {str(e)}]"

@dataclass
class AnalysisResult:
    model: str
    technique_id: str
    technique_name: str
    content: str

@dataclass
class CritiqueResult:
    reviewer_model: str
    target_technique_id: str
    content: str

class RedTeamCouncil:
    def __init__(self):
        self.llm = LLMClient()

    async def run_session(self, thesis: str, context: str, selected_techniques: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Runs the full Red Team Council session.
        """
        # 1. Setup & Assignment
        if not selected_techniques:
            selected_techniques = DEFAULT_TECHNIQUES
        
        techniques = [TechniqueRegistry.get(t_id) for t_id in selected_techniques if TechniqueRegistry.get(t_id)]
        
        # Assign techniques to models
        assignments = self._assign_techniques(techniques)
        
        # 2. Stage 2: Red Team Analysis (Parallel)
        print("Starting Stage 2: Red Team Analysis...")
        analysis_tasks = []
        for model, technique in assignments:
            analysis_tasks.append(self._run_analysis(model, technique, thesis, context))
        
        analyses: List[AnalysisResult] = await asyncio.gather(*analysis_tasks)
        
        # 3. Stage 3: Cross-Critique (Parallel)
        print("Starting Stage 3: Cross-Critique...")
        critique_tasks = []
        
        # Simple round-robin critique assignment
        # Each analysis is critiqued by the next model in the list of available models
        # We use the full pool of RED_TEAM_MODELS for critiquing
        reviewers = list(RED_TEAM_MODELS)
        
        for i, analysis in enumerate(analyses):
            # Pick a reviewer. If we have enough models, pick one that isn't the author.
            reviewer_index = (i + 1) % len(reviewers)
            reviewer = reviewers[reviewer_index]
            
            # If by chance the reviewer is the same (e.g. only 1 model configured), so be it.
            # But if we have >1 model, ensure we don't self-critique if possible.
            if reviewer == analysis.model and len(reviewers) > 1:
                 reviewer = reviewers[(i + 2) % len(reviewers)]
            
            critique_tasks.append(self._run_critique(reviewer, thesis, analysis))

        critiques: List[CritiqueResult] = await asyncio.gather(*critique_tasks)

        # 4. Stage 4: Synthesis
        print("Starting Stage 4: Synthesis...")
        report = await self._synthesize_report(thesis, context, analyses, critiques)

        return {
            "thesis": thesis,
            "context": context,
            "analyses": [
                {
                    "model": a.model,
                    "technique": a.technique_name,
                    "content": a.content
                } for a in analyses
            ],
            "critiques": [
                {
                    "reviewer": c.reviewer_model,
                    "target_technique": c.target_technique_id,
                    "content": c.content
                } for c in critiques
            ],
            "synthesis": report
        }

    def _assign_techniques(self, techniques: List[RedTeamTechnique]) -> List[tuple]:
        """
        Assigns techniques to models based on the strategy.
        Returns list of (model, technique) tuples.
        """
        assignments = []
        models = list(RED_TEAM_MODELS)
        
        if ASSIGNMENT_STRATEGY == "round_robin":
            for i, technique in enumerate(techniques):
                model = models[i % len(models)]
                assignments.append((model, technique))
        
        return assignments

    async def _run_analysis(self, model: str, technique: RedTeamTechnique, thesis: str, context: str) -> AnalysisResult:
        prompt = technique.get_prompt(thesis, context)
        response = await self.llm.generate(model, prompt, system_prompt="You are a member of the Red Team Council.")
        return AnalysisResult(model=model, technique_id=technique.id, technique_name=technique.name, content=response)

    async def _run_critique(self, reviewer: str, thesis: str, analysis: AnalysisResult) -> CritiqueResult:
        prompt = CROSS_CRITIQUE_PROMPT.format(
            thesis=thesis,
            analysis=analysis.content,
            technique_name=analysis.technique_name
        )
        response = await self.llm.generate(reviewer, prompt, system_prompt="You are a critical reviewer in the Red Team Council.")
        return CritiqueResult(reviewer_model=reviewer, target_technique_id=analysis.technique_id, content=response)

    async def _synthesize_report(self, thesis: str, context: str, analyses: List[AnalysisResult], critiques: List[CritiqueResult]) -> str:
        # Format analyses for the prompt
        analyses_text = "\n\n".join([
            f"--- ANALYSIS BY {a.model} USING {a.technique_name} ---\n{a.content}"
            for a in analyses
        ])
        
        # Format critiques
        critiques_text = "\n\n".join([
            f"--- CRITIQUE BY {c.reviewer_model} ON {c.target_technique_id} ---\n{c.content}"
            for c in critiques
        ])

        prompt = SYNTHESIS_PROMPT.format(
            thesis=thesis,
            context=context,
            analyses=analyses_text,
            cross_critiques=critiques_text
        )
        
        response = await self.llm.generate(CHAIRMAN_MODEL, prompt, system_prompt="You are the Chairman of the Red Team Council.")
        return response
