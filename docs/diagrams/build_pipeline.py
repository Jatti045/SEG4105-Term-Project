"""Build an editable draw.io data pipeline diagram from pipeline.json.

Usage: python build_pipeline.py [pipeline.json] [out.drawio]

Sources and sinks are drawn like DFD external entities, stages as rounded
boxes inside the backend group, and data stores with the Gane-Sarson store
shape from build_drawio.py, so the diagram matches the DFDs and ERD. As in
the DFD specs, the JSON "layout" section gives each box and each flow's route
as an absolute polyline from the source edge to the target edge.
"""

import json
import sys
import textwrap
import xml.etree.ElementTree as ET
from pathlib import Path

from build_drawio import FONT, LABEL_WRAP, STROKE, YELLOW, add_store, cell, label_geometry

GROUP_FILL = "#F5F5F5"


def add_group(root, cid, group, box):
    cell(root, cid, group["name"],
         f"rounded=1;arcSize=4;whiteSpace=wrap;html=1;fillColor={GROUP_FILL};strokeColor=#666666;"
         f"dashed=1;verticalAlign=top;align=left;spacingLeft=10;spacingTop=4;fontSize=12;fontStyle=1;{FONT}",
         geo=(box["x"], box["y"], box["w"], box["h"]))


def add_endpoint(root, cid, node, box):
    """A source or sink: a DFD external entity box with a detail line."""
    value = f"<b>{node['name']}</b><br>{node['detail']}"
    cell(root, cid, value,
         f"rounded=0;whiteSpace=wrap;html=1;fillColor={YELLOW};strokeColor={STROKE};fontSize=11;{FONT}",
         geo=(box["x"], box["y"], box["w"], box["h"]))


def add_stage(root, cid, stage, box):
    value = f"<b>{stage['id']} · {stage['name']}</b><br>{stage['detail']}"
    stroke = "strokeWidth=3;" if stage.get("highlight") else ""
    cell(root, cid, value,
         f"rounded=1;arcSize=10;whiteSpace=wrap;html=1;fillColor={YELLOW};strokeColor={STROKE};{stroke}"
         f"fontSize=11;spacing=8;{FONT}",
         geo=(box["x"], box["y"], box["w"], box["h"]))


def on_edge(point, box):
    x, y = point
    inside_x = box["x"] <= x <= box["x"] + box["w"]
    inside_y = box["y"] <= y <= box["y"] + box["h"]
    return (inside_x and y in (box["y"], box["y"] + box["h"])) or \
           (inside_y and x in (box["x"], box["x"] + box["w"]))


def add_flow(root, flow, route, src_id, src_box, dst_id, dst_box):
    path = route["path"]
    (sx, sy), (tx, ty) = path[0], path[-1]
    lines = textwrap.wrap(flow.get("label", ""), route.get("label_wrap", LABEL_WRAP))
    start = "startArrow=open;startSize=10;" if flow.get("bidirectional") else "startArrow=none;"
    dashed = "dashed=1;" if flow.get("dashed") else ""
    style = (
        f"edgeStyle=none;rounded=0;html=1;endArrow=open;endSize=10;{start}{dashed}"
        "jumpStyle=arc;jumpSize=10;"
        f"strokeColor={STROKE};fontSize=11;{FONT}labelBackgroundColor=none;align=center;"
        f"exitX={(sx - src_box['x']) / src_box['w']:.4f};exitY={(sy - src_box['y']) / src_box['h']:.4f};"
        "exitDx=0;exitDy=0;exitPerimeter=0;"
        f"entryX={(tx - dst_box['x']) / dst_box['w']:.4f};entryY={(ty - dst_box['y']) / dst_box['h']:.4f};"
        "entryDx=0;entryDy=0;entryPerimeter=0;"
    )
    c, g = cell(root, f"flow-{flow['id']}", "<br>".join(lines), style, vertex=False)
    c.set("source", src_id)
    c.set("target", dst_id)
    g.set("relative", "1")
    if len(path) > 2:
        pts = ET.SubElement(g, "Array", {"as": "points"})
        for x, y in path[1:-1]:
            ET.SubElement(pts, "mxPoint", {"x": str(x), "y": str(y)})
    if lines:
        rel, (ox, oy) = label_geometry(path, route, lines)
        g.set("x", f"{rel:.4f}")
        ET.SubElement(g, "mxPoint", {"x": f"{ox:.1f}", "y": f"{oy:.1f}", "as": "offset"})


def check(spec):
    """Every flow joins known nodes, has a route, and starts and ends on its boxes' edges."""
    nodes, routes = spec["layout"]["nodes"], spec["layout"]["flows"]
    known = {n["id"] for key in ("sources", "sinks", "groups", "stages", "data_stores") for n in spec[key]}
    errors = [f"{n} has no layout box" for n in known if n not in nodes]
    for f in spec["flows"]:
        for end in ("from", "to"):
            if f[end] not in known:
                errors.append(f'{f["id"]}: unknown node {f[end]}')
        route = routes.get(f["id"])
        if route is None:
            errors.append(f'{f["id"]} has no route')
            continue
        if f["from"] in nodes and not on_edge(route["path"][0], nodes[f["from"]]):
            errors.append(f'{f["id"]} does not start on the edge of {f["from"]}')
        if f["to"] in nodes and not on_edge(route["path"][-1], nodes[f["to"]]):
            errors.append(f'{f["id"]} does not end on the edge of {f["to"]}')
    if errors:
        raise SystemExit("Pipeline check failed:\n  " + "\n  ".join(errors))


def build(spec):
    check(spec)
    nodes, routes = spec["layout"]["nodes"], spec["layout"]["flows"]

    mxfile = ET.Element("mxfile", {"host": "build_pipeline.py"})
    diagram = ET.SubElement(mxfile, "diagram", {"id": "pipeline", "name": spec["diagram"]})
    model = ET.SubElement(diagram, "mxGraphModel", {
        "grid": "1", "gridSize": "10", "guides": "1", "page": "0", "background": "#FFFFFF"})
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", {"id": "0"})
    ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})

    ids = {}
    for g in spec["groups"]:  # first, so they sit behind everything else
        ids[g["id"]] = f"group-{g['id']}"
        add_group(root, ids[g["id"]], g, nodes[g["id"]])
    for n in spec["sources"] + spec["sinks"]:
        ids[n["id"]] = f"ent-{n['id']}"
        add_endpoint(root, ids[n["id"]], n, nodes[n["id"]])
    for s in spec["stages"]:
        ids[s["id"]] = f"stage-{s['id']}"
        add_stage(root, ids[s["id"]], s, nodes[s["id"]])
    for d in spec["data_stores"]:
        ids[d["id"]] = f"store-{d['id']}"
        name = f"{d['name']}: <i>{d['contents']}</i>" if d.get("contents") else d["name"]
        store = {"id": d["id"], "name": name}
        add_store(root, ids[d["id"]], store, nodes[d["id"]])
    for f in spec["flows"]:
        add_flow(root, f, routes[f["id"]], ids[f["from"]], nodes[f["from"]], ids[f["to"]], nodes[f["to"]])

    ET.indent(mxfile)
    return ET.tostring(mxfile, encoding="unicode")


def main():
    here = Path(__file__).parent
    spec_path = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "pipeline.json"
    out_path = Path(sys.argv[2]) if len(sys.argv) > 2 else spec_path.with_suffix(".drawio")
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out_path.write_text(build(spec), encoding="utf-8")
    print(f"wrote {out_path.name}")


if __name__ == "__main__":
    main()
