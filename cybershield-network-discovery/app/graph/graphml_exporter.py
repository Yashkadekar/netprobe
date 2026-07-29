from typing import Dict, Any
import xml.etree.ElementTree as ET

class GraphMLExporter:
    @staticmethod
    def export_graphml(graph: Dict[str, Any]) -> str:
        graphml = ET.Element("graphml", xmlns="http://graphml.graphdrawing.org/xmlns")
        
        # Define key data schemas
        k1 = ET.SubElement(graphml, "key", id="d0", **{"for": "node", "attr.name": "label", "attr.type": "string"})
        k2 = ET.SubElement(graphml, "key", id="d1", **{"for": "node", "attr.type": "string", "attr.name": "type"})

        g = ET.SubElement(graphml, "graph", id="G", edgedefault="directed")

        for n in graph.get("nodes", []):
            node = ET.SubElement(g, "node", id=n["id"])
            d0 = ET.SubElement(node, "data", key="d0")
            d0.text = n.get("label", n["id"])
            d1 = ET.SubElement(node, "data", key="d1")
            d1.text = n.get("type", "node")

        edge_idx = 0
        for e in graph.get("edges", []):
            edge_idx += 1
            ET.SubElement(g, "edge", id=f"e{edge_idx}", source=e["source"], target=e["target"])

        return ET.tostring(graphml, encoding="utf-8", xml_declaration=True).decode("utf-8")

graphml_exporter = GraphMLExporter()
