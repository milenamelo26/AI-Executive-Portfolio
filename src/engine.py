import os
import json
from typing import List, Any
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Esquemas de datos para forzar respuestas estructurantes en Gemini
class RubricScore(BaseModel):
    core_stack_score: float = Field(..., description="Weight: 40%")
    architecture_score: float = Field(..., description="Weight: 30%")
    growth_impact_score: float = Field(..., description="Weight: 20%")
    contextual_score: float = Field(..., description="Weight: 10%")
    dei_compliance_verified: bool = Field(default=True)

class SourcedCandidate(BaseModel):
    source_url: str
    estimated_experience_years: int
    core_stack_match: List[str]
    rubric_breakdown: RubricScore
    sourcing_rationale: str
    confidence_score: float

class SourcingPipelineResponse(BaseModel):
    search_queries_executed: List[str]
    discovered_talent_pool: List[SourcedCandidate]
    execution_summary: str

class GovernanceTalentEngine:
    def __init__(self, model_name: str = "gemini-1.5-pro"):
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("Critical Security Error: GEMINI_API_KEY environment variable is missing.")
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name
        self.system_instruction = """
        You are a Senior People Operations Architect. Evaluate the candidate profiles based strictly on technical merit.
        Strict DEI Compliance: Disregard proxy variables (gender markers, names, specific university pedigree) to avoid bias.
        Calculate the confidence_score based on the weighted mathematical matrix.
        """

    def audit_and_align_pool(self, vacancy_description: str, raw_candidates: List[Any]) -> SourcingPipelineResponse:
        candidates_payload = []
        for idx, c in enumerate(raw_candidates):
            candidates_payload.append({
                "url": c.source_url,
                "years_exp": c.estimated_experience_years,
                "detected_skills": c.core_stack_match,
                "resume_text": c.raw_resume_text
            })

        prompt_content = f"Target Vacancy:\n{vacancy_description}\n\nCandidates Pool:\n{json.dumps(candidates_payload)}"

        # Configuración del agente con control estricto de temperatura (baja alucinación)
        config = types.GenerateContentConfig(
            system_instruction=self.system_instruction,
            temperature=0.1,
            response_mime_type="application/json",
            response_schema=SourcingPipelineResponse,
            tools=[{"type": "google_search"}]
        )

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt_content,
            config=config
        )
        return response.parsed
