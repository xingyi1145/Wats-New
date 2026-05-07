import re
from pydantic import BaseModel, Field
from google import genai # Or OpenAI/Anthropic depending on your stack

class EvaluationResult(BaseModel):
    is_approved: bool = Field(description="True if score >= 7 and no red flags exist.")
    utility_score: int = Field(description="Score from 1 to 10 based on the cynical rubric.")
    reasoning: str = Field(description="A brutal, one-sentence explanation for the score.")
    extracted_tags: list[str] = Field(description="3-5 highly specific technical tags (e.g., 'distributed systems', 'pytorch').")

class RuthlessEvaluator:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def _pass_one_binary_filter(self, text: str) -> bool:
        """
        Cheap, deterministic regex checks to instantly kill garbage without burning LLM tokens.
        Returns False if the text hits a hard rejection constraint.
        """
        text_lower = text.lower()
        
        # 1. Kill expired dates (Requires a more robust date parser in production, but regex works for a prototype)
        if re.search(r'deadline (passed|closed|was)', text_lower):
            return False
            
        # 2. Kill strictly incompatible roles 
        # (e.g., filtering out roles requiring extensive senior experience or specific grant eligibility)
        kill_phrases = [
            "swpp eligible only", 
            "must be a us citizen", 
            "5+ years of industry experience",
            "senior engineer",
            "security clearance required"
        ]
        if any(phrase in text_lower for phrase in kill_phrases):
            return False
            
        # 3. Pay-to-play scams
        if re.search(r'(application fee|pay to participate|tuition required)', text_lower):
            return False

        return True

    def _pass_two_cynical_rubric(self, text: str, source_url: str) -> EvaluationResult:
        """
        The expensive LLM pass. Uses structured outputs to enforce a harsh grading scale.
        """
        system_prompt = """
        You are a cynical, highly ambitious, and ruthlessly efficient first-year software engineering undergraduate. 
        Your time is your most valuable asset. You are evaluating raw text scraped from the web to see if it is worth your attention.

        Your criteria for a HIGH SCORE (8-10):
        - A hidden, niche opportunity (e.g., an under-the-radar professor looking for a research assistant).
        - High-signal technical work (e.g., building complex systems, machine learning, deep backend work).
        - Direct access to funding, high-tier mentorship, or a prestigious network.

        Your criteria for a LOW SCORE (1-4):
        - Generic corporate PR blogs disguised as "career advice".
        - "Hackathons" that are just thinly veiled marketing funnels for a company's API.
        - Unpaid, equity-only startup ideas from non-technical founders.
        - Opportunities restricted to specific demographics you don't fit.

        Analyze the text brutally. Be extremely stingy with scores above 7. 
        If it reads like corporate spam, give it a 2 and reject it.
        """

        user_prompt = f"Source URL: {source_url}\n\nRaw Text:\n{text}"

        # Assuming usage of an LLM SDK that supports structured Pydantic outputs
        response = self.llm_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_prompt,
            config=genai.types.GenerateContentConfig(
                system_instruction=system_prompt,
                response_mime_type="application/json",
                response_schema=EvaluationResult
            )
        )
        
        return response.parsed

    def evaluate_opportunity(self, text: str, source_url: str) -> dict:
        """The main orchestration method."""
        # 1. Fast execution
        if not self._pass_one_binary_filter(text):
            return {
                "status": "rejected", 
                "reason": "Failed binary constraints (e.g., SWPP/Citizenship/Experience requirements)."
            }

        # 2. Deep evaluation
        try:
            llm_result = self._pass_two_cynical_rubric(text, source_url)
            
            if llm_result.is_approved and llm_result.utility_score >= 7:
                return {
                    "status": "approved",
                    "score": llm_result.utility_score,
                    "reason": llm_result.reasoning,
                    "tags": llm_result.extracted_tags
                }
            else:
                return {
                    "status": "rejected",
                    "reason": f"LLM Score {llm_result.utility_score}: {llm_result.reasoning}"
                }
        except Exception as e:
            return {"status": "error", "reason": str(e)}