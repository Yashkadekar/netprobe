from app.schemas.intelligence import LLMExecutiveSummaryDetail
from app.ai_engine.llm_provider import llm_provider

class LLMSummaryService:
    async def generate_ai_summaries(self, target: str) -> LLMExecutiveSummaryDetail:
        prompt = f"Synthesize security intelligence for target scope '{target}'."
        exec_sum = await llm_provider.generate_summary(prompt, style="Executive")
        tech_sum = await llm_provider.generate_summary(prompt, style="Technical")
        soc_alert = await llm_provider.generate_summary(prompt, style="SOC Analyst")
        comp_sum = await llm_provider.generate_summary(prompt, style="Compliance")

        return LLMExecutiveSummaryDetail(
            executive_summary=exec_sum,
            technical_summary=tech_sum,
            soc_analyst_alert=soc_alert,
            compliance_summary=comp_sum
        )

llm_summary_service = LLMSummaryService()
