"""Check the supplementary obstruction plate against the published host table."""
from itertools import combinations
from pathlib import Path
import re
import xml.etree.ElementTree as ET

if not __debug__:
    raise SystemExit("Enable assertions.")
root = Path(__file__).resolve().parent
table = (root.parent / "Five.tex").read_text().split(r"\label{tab:host}")[1].split(r"\end{table}")[0]
matches = re.findall(r"(\d+)\s*&\s*(\d+,\d+,\d+)\s*&\s*(\d+,\d+)", table)
rows = sorted((int(i),tuple(map(int,t.split(","))),tuple(map(int,e.split(","))))
              for i,t,e in matches)
assert [i for i,t,e in rows] == list(range(23))
labels=[set(combinations(sorted(t),2)) for i,t,e in rows]
conflicts={(i,j) for i,j in combinations(range(23),2) if labels[i]&labels[j]}
rim={tuple(sorted((i,(i+1)%23))) for i in range(23)}
chords=conflicts-rim
assert len(conflicts)==29 and len(chords)==6
red={e for i,t,e in rows}
assert all(labels[i]&labels[j]&red for i,j in chords)
plate=ET.parse(root/"six-exception-obstruction.svg").getroot()
nodes={int(x.attrib["data-vertex"]):x for x in plate.iter() if "data-vertex" in x.attrib}
drawn={tuple(map(int,x.attrib["data-edge"].split(","))):x for x in plate.iter()
       if "data-edge" in x.attrib}
assert set(nodes)==set(range(23)) and set(drawn)==conflicts
assert {e for e,x in drawn.items() if "stroke-dasharray" in x.attrib}==chords
assert {i for i,x in nodes.items() if x.tag.endswith("rect")}=={i for e in chords for i in e}
selected={i for i,x in nodes.items() if x.attrib["data-selected"]=="1"}
assert selected=={1,3,5,7,9,11,13,16,19,22}
assert not any({i,j}<=selected for i,j in conflicts)
def center(node):
    a=node.attrib
    if node.tag.endswith("rect"):
        return (float(a["x"])+float(a["width"])/2,float(a["y"])+float(a["height"])/2)
    return float(a["cx"]),float(a["cy"])
for (u,v),x in drawn.items():
    a=x.attrib
    for pt,coords in ((u,("x1","y1")),(v,("x2","y2"))):
        assert all(abs(float(a[k])-z)<0.03 for k,z in zip(coords,center(nodes[pt])))
def path_edges(seq):
    return {tuple(sorted((u,v))) for u,v in zip(seq,seq[1:])}
squares=[[0,1,14,15],[7,8,16,17],[12,13,18,19]]
square_edges=set().union(*(path_edges(s+s[:1]) for s in squares))
connectors=[[15,16],[1,2,3,4,5,6,7],[17,18],[8,9,10,11,12],[13,14],[19,20,21,22,0]]
con_edges=set().union(*(path_edges(s) for s in connectors))
assert square_edges.isdisjoint(con_edges) and square_edges|con_edges==conflicts
assert sum(len(s)-1 for s in connectors)+6==23
print("PASS: all 23 nodes, 29 drawn conflict edges, 6 chords, 10 selected labels and three-square parity decomposition.")
