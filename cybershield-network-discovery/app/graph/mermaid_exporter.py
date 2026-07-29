from typing import Dict, Any

class MermaidExporter:
    @staticmethod
    def export_mermaid(graph: Dict[str, Any]) -> str:
        lines = ["flowchart TD"]
        nodes = {n["id"]: n for n in graph.get("nodes", [])}

        for n_id, n in nodes.items():
            safe_id = n_id.replace(".", "_").replace("/", "_").replace("-", "_").replace(":", "_")
            label = n.get("label", n_id)
            if n.get("type") == "root":
                lines.append(f'    {safe_id}["🌐 {label}"]')
            elif n.get("type") == "subnet":
                lines.append(f'    {safe_id}[["📐 {label}"]]')
            else:
                lines.append(f'    {safe_id}["💻 {label}"]')

        for e in graph.get("edges", []):
            src = e["source"].replace(".", "_").replace("/", "_").replace("-", "_").replace(":", "_")
            tgt = e["target"].replace(".", "_").replace("/", "_").replace("-", "_").replace(":", "_")
            rel = e.get("relationship", "connects")
            lines.append(f'    {src} -->|{rel}| {tgt}')

        return "\n".join(lines)

mermaid_exporter = MermaidExporter()
