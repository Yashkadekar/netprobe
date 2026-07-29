from app.platform.providers.openai_provider import openai_provider

class AISummaryService:
    async def generate_platform_summary(self, target: str, style: str = "Executive") -> str:
        prompt = f"Synthesize CyberShield AI security posture for target scope '{target}' under {style} perspective."
        return await openai_provider.generate_completion(prompt, system_prompt="You are CyberShield AI Platform Intelligence Engine.")

ai_summary_service = AISummaryService()
