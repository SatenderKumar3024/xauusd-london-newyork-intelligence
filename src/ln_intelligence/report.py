"""Render actual offline preview output, never a production LN PDF."""

from html import escape
from .snapshot import verify


def render_html(envelope):
    if not verify(envelope):
        raise ValueError("snapshot integrity failure")
    p = envelope["packet"]
    if p["data_kind"] != "SYNTHETIC" or p["market_verdict"] is not None:
        raise ValueError("only synthetic no-verdict packets may be rendered")
    def e(value):
        return escape(str(value), quote=True)
    def line(label, value):
        return "<tr><th>"+e(label)+"</th><td>"+e(value)+"</td></tr>"
    rows = "".join(line(k,v) for k,v in p["coverage"].items())
    geometry = p["geometry_example"]
    geo = "".join("<tr><th>"+e(k)+"</th><td>"+e(v["risk"])+"</td><td>"+
                  e(v["gross_rr"][0])+"</td><td>"+e(v["gross_rr"][1])+"</td></tr>"
                  for k,v in geometry["rows"].items())
    events = "".join("<li>"+e(event)+"</li>" for event in p["events"])
    interval = p["session"]["overlap"]["Asia/Kolkata"]
    return """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Offline XAU/USD research preview</title>
<style>body{font:16px/1.6 system-ui,sans-serif;background:#0c1425;color:#f1f5f9;margin:0}
main{max-width:1000px;margin:auto;padding:24px}h1{line-height:1.2}
h2{color:#7dd3fc}section{background:#17243a;border:1px solid #42536b;padding:20px;border-radius:12px;margin:16px 0}
.warning{border-left:5px solid #fbbf24;color:#fde68a}table{border-collapse:collapse;width:100%}
th,td{padding:8px;text-align:left;border-bottom:1px solid #42536b}code{overflow-wrap:anywhere}
ol{padding-left:24px}li{padding:5px;border-left:3px solid #2dd4bf;padding-left:12px}
small{color:#b6c5da}</style></head><body><main>
<h1>XAU/USD · Offline research preview</h1>
<section class="warning"><strong>SYNTHETIC ONLY</strong><br>
No market quotes, trade recommendation, data retrieval or production report.
The supplied LN V1.2 contracts remain incompatible. Q40 remains PENDING_RENDER.</section>
<section><h2>Session reference</h2><p>Earlier Master convention, not venue hours.</p><p>IST: """+e(interval[0])+" to "+e(interval[1])+"""</p></section>
<section><h2>Evidence coverage</h2><table>"""+rows+"""</table></section>
<section><h2>Recorded offline workflow</h2><ol>"""+events+"""</ol></section>
<section><h2>Hand-checkable geometry fixture</h2><p>Invented reference prices, gross ratios only. No plan or market signal.</p>
<table><tr><th>Entry</th><th>Risk</th><th>TP1 R:R</th><th>TP2 R:R</th></tr>"""+geo+"""</table></section>
<section><h2>Snapshot integrity</h2><p>Schema: """+e(p["schema_version"])+"""</p><p><code>"""+e(envelope["sha256"])+"""</code></p>
<small>Preview hash, not LN04-CANON/1 or PDF byte hash.</small></section>
</main></body></html>"""
