from typing import List, Dict, Any
from app.schemas.intelligence import KnowledgeGraphDetail, KnowledgeGraphNodeDetail, KnowledgeGraphEdgeDetail
from app.ai_engine.knowledge_graph_engine import knowledge_graph_engine

class KnowledgeGraphService:
    async def build_asset_knowledge_graph(self, target: str, inventory: List[Dict[str, Any]]) -> KnowledgeGraphDetail:
        kg = knowledge_graph_engine.build_knowledge_graph(target, inventory)

        nodes = [KnowledgeGraphNodeDetail(id=n["id"], name=n["name"], type=n["type"], category=n["category"]) for n in kg["nodes"]]
        edges = [KnowledgeGraphEdgeDetail(source=e["source"], target=e["target"], relationship=e["relationship"]) for e in kg["edges"]]

        return KnowledgeGraphDetail(nodes=nodes, edges=edges)

knowledge_graph_service = KnowledgeGraphService()
