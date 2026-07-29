from typing import List, Dict, Any
from app.schemas.intelligence import RiskScoringDetail

class RiskScoringService:
    async def evaluate_risk_scoring(self, inventory: List[Dict[str, Any]], anomalies: List[Any]) -> RiskScoringDetail:
        host_count = len(inventory)
        service_count = sum(len(item.get("services", [])) for item in inventory)
        high_anomalies = [a for a in anomalies if getattr(a, "severity", "") in ("HIGH", "CRITICAL")]

        # Dynamic risk score calculation algorithm
        score = 10.0 + (host_count * 1.5) + (service_count * 0.8) + (len(high_anomalies) * 12.5)
        score = min(score, 100.0)

        if score < 30.0:
            severity = "LOW"
        elif score < 60.0:
            severity = "MEDIUM"
        elif score < 85.0:
            severity = "HIGH"
        else:
            severity = "CRITICAL"

        factors = []
        if host_count > 0:
            factors.append(f"Target network scope contains {host_count} active hosts and {service_count} open service ports.")
        if high_anomalies:
            factors.append(f"Identified {len(high_anomalies)} high/critical risk anomaly vectors requiring immediate remediation.")
        else:
            factors.append("No critical anomaly vectors identified across current target scope.")

        return RiskScoringDetail(
            overall_risk_score=round(score, 1),
            severity_rating=severity,
            risk_factors=factors,
            confidence_score=0.95
        )

risk_scoring_service = RiskScoringService()
