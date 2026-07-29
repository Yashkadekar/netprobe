from datetime import datetime, timezone
from pydantic import BaseModel, Field

class DataProvenance(BaseModel):
    source_name: str = Field(..., example="RIPE Stat / ARIN RDAP")
    api_used: str = Field(..., example="https://stat.ripe.net/data/prefix-overview")
    collection_time: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    confidence_score: float = Field(1.0, ge=0.0, le=1.0, description="Confidence score from 0.0 to 1.0")
    retrieval_method: str = Field("REST API Async", example="REST API Async / Cache")
