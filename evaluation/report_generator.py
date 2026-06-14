# ─────────────────────────────────────────────────────────────────────────────
# report_generator.py
#
# Responsibilities:
#   • Generate evaluation report (JSON + HTML)
# ─────────────────────────────────────────────────────────────────────────────


import json


class ReportGenerator:

    def to_json(self, results, output_path="report.json"):

        with open(output_path, "w") as f:
            json.dump(results, f, indent=4)

        return output_path

    def to_html(self, results, output_path="report.html"):

        html = """
        <html>
        <head><title>RAG Evaluation Report</title></head>
        <body>
        <h1>Evaluation Report</h1>
        """

        for r in results:
            html += f"""
            <div style="margin-bottom:20px;">
                <h3>Query: {r['query']}</h3>
                <p><b>Recall:</b> {r['retrieval']['recall']}</p>
                <p><b>MRR:</b> {r['retrieval']['mrr']}</p>
                <p><b>Faithfulness:</b> {r['generation']['faithfulness']}</p>
                <p><b>Latency:</b> {r['system']['latency']:.2f}s</p>
            </div>
            """

        html += "</body></html>"

        with open(output_path, "w") as f:
            f.write(html)

        return output_path