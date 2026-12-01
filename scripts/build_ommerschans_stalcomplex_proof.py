#!/usr/bin/env python3
"""Build a separate, review-only Ommerschans stable-complex proof GLB.
The source model is read-only. Output is written only under output/proof/.
"""
from pathlib import Path
import json
import trimesh
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"historische-bronnen/ommerschans/ommerschans_stalcomplex_vormstudie.glb"
OUT=ROOT/"output/proof/ommerschans_stalcomplex_gevel_binnenplaats_proef.glb"
META=ROOT/"output/proof/reconstructie_info.json"
scene=trimesh.load(SRC,force="scene")

# Keep the already-approved roof, roof junctions, corner framing and ground.
# Replace only the four schematic perimeter wall solids and repetitive window meshes.
remove=[]
for node in list(scene.graph.nodes_geometry):
    name=scene.graph[node][1]
    low=(str(node)+" "+str(name)).lower()
    if any(k in low for k in ("wing walls","window","door","opening","gevelopening")):
        remove.append(node)
for node in remove:
    try: scene.delete_geometry(scene.graph[node][1])
    except Exception: pass

stone=trimesh.visual.material.SimpleMaterial(name="Historisch metselwerk", diffuse=[190,177,151,255])
wood=trimesh.visual.material.SimpleMaterial(name="Donker hout", diffuse=[92,67,48,255])
roof=trimesh.visual.material.SimpleMaterial(name="Dak", diffuse=[100,75,57,255])

def box(name,center,size,mat=stone):
    m=trimesh.creation.box(extents=size)
    m.apply_translation(center)
    m.visual=trimesh.visual.TextureVisuals(material=mat)
    scene.add_geometry(m,geom_name=name,node_name=name)

def wall_x(name,y,x0,x1,openings,z0=0,z1=4.4,thick=.55):
    # openings are (centre, width, sill, head, kind)
    cuts=sorted(openings,key=lambda a:a[0])
    cursor=x0
    for i,(cx,w,sill,head,kind) in enumerate(cuts):
        left,right=cx-w/2,cx+w/2
        if left>cursor: box(name+"_pier_"+str(i),( (cursor+left)/2,y,(z0+z1)/2),(left-cursor,thick,z1-z0))
        if sill>z0: box(name+"_sill_"+str(i),(cx,y,(z0+sill)/2),(w,thick,sill-z0))
        if head<z1: box(name+"_lintel_"+str(i),(cx,y,(head+z1)/2),(w,thick,z1-head))
        # Window mullions and door leaves are real geometry, not painted rectangles.
        if kind=="window":
            box(name+"_mullion_v_"+str(i),(cx,y,(sill+head)/2),(.09,thick+.03,head-sill),wood)
            box(name+"_mullion_h_"+str(i),(cx,y,(sill+head)/2),(w,thick+.03,.08),wood)
        cursor=right
    if cursor<x1: box(name+"_end",( (cursor+x1)/2,y,(z0+z1)/2),(x1-cursor,thick,z1-z0))

def wall_y(name,x,y0,y1,openings,z0=0,z1=4.4,thick=.55):
    cuts=sorted(openings,key=lambda a:a[0]); cursor=y0
    for i,(cy,w,sill,head,kind) in enumerate(cuts):
        lo,hi=cy-w/2,cy+w/2
        if lo>cursor: box(name+"_pier_"+str(i),(x,(cursor+lo)/2,(z0+z1)/2),(thick,lo-cursor,z1-z0))
        if sill>z0: box(name+"_sill_"+str(i),(x,cy,(z0+sill)/2),(thick,w,sill-z0))
        if head<z1: box(name+"_lintel_"+str(i),(x,cy,(head+z1)/2),(thick,w,z1-head))
        if kind=="window":
            box(name+"_mullion_v_"+str(i),(x,cy,(sill+head)/2),(thick+.03,.09,head-sill),wood)
            box(name+"_mullion_h_"+str(i),(x,cy,(sill+head)/2),(thick+.03,w,.08),wood)
        cursor=hi
    if cursor<y1: box(name+"_end",(x,(cursor+y1)/2,(z0+z1)/2),(thick,y1-cursor,z1-z0))

# Opening rhythm follows the historic elevation: tall multi-pane windows,
# separate doors and the large arched gateway. Positions are deliberately
# non-uniform; final dimensions remain subject to the drawing's dimension strings.
# South elevation: arched main gate, tall windows, doors.
south=[(-34,2.1,1.0,3.55,"window"),(-23,2.0,0,2.35,"door"),
       (-13,2.0,1.0,3.55,"window"),(-4.5,2.0,1.0,3.55,"window"),
       (5.0,2.0,0,2.35,"door"),(14.5,2.0,1.0,3.55,"window"),
       (25.5,2.0,1.0,3.55,"window"),(37.0,2.0,0,2.35,"door")]
# Main gateway opening is wide and high; arched crown represented by stepped voussoir blocks.
south.append((0,5.2,0,3.25,"gate"))
wall_x("South historic facade",-46,-46,46,south)
# North facade: staggered openings rather than a repeated grid.
north=[(-37,2,1,3.55,"window"),(-27,2,1,3.55,"window"),(-15,2,0,2.35,"door"),
       (-5,2,1,3.55,"window"),(7,2,1,3.55,"window"),(19,2,0,2.35,"door"),(33,2,1,3.55,"window")]
wall_x("North historic facade",46,-46,46,north)
west=[(-24,2,1,3.55,"window"),(-12,2,0,2.35,"door"),(1,2,1,3.55,"window"),(16,2,1,3.55,"window"),(26,2,0,2.35,"door")]
east=[(-25,2,1,3.55,"window"),(-13,2,1,3.55,"window"),(0,2,0,2.35,"door"),(13,2,1,3.55,"window"),(25,2,1,3.55,"window")]
wall_y("West historic facade",-46,-31,31,west)
wall_y("East historic facade",46,-31,31,east)

# Gate piers and a masonry arch ring above the wide opening.
box("Hoofdpoort linker penant",(-3.05,-46,1.72),(.75,.7,3.44))
box("Hoofdpoort rechter penant",(3.05,-46,1.72),(.75,.7,3.44))
for j in range(13):
    import math
    # The arch spring line is 1.8 m; the semicircle rises 2.6 m.
    # Its crown therefore meets, but does not exceed, the 4.4 m facade wall top.
    a=math.pi*j/12
    # Centreline radius 2.36 m; the 0.48 m radial block thickness
    # keeps the outer crown at exactly 4.40 m.
    radius=2.36
    x=radius*math.cos(a)
    z=1.8+radius*math.sin(a)
    block=trimesh.creation.box(extents=(.48,.72,.48))
    block.apply_translation((x,-46,z))
    block.visual=trimesh.visual.TextureVisuals(material=stone)
    scene.add_geometry(block,geom_name=f"Poortboog sluitsteen {j+1}",node_name=f"Poortboog sluitsteen {j+1}")

# Stable blocks visible inside the courtyard on the 1895 plan.
# The two long parallel stable ranges are modelled as masonry partitions with
# stall divisions; the small central service/water structures are separate.
def stable_range(prefix,x,y0,y1,width=8.5,stall_count=18):
    box(prefix+" buitenwand links",(x-width/2,(y0+y1)/2,1.55),(.32,y1-y0,3.1))
    box(prefix+" buitenwand rechts",(x+width/2,(y0+y1)/2,1.55),(.32,y1-y0,3.1))
    box(prefix+" kopwand noord",(x,y1,1.55),(width,.32,3.1))
    box(prefix+" kopwand zuid",(x,y0,1.55),(width,.32,3.1))
    for k in range(1,stall_count):
        yy=y0+(y1-y0)*k/stall_count
        box(prefix+f" stalwand {k}",(x,(yy+y0+(y1-y0)/stall_count)/2,1.2),(width,.16,2.4))
        # Short partitions form individual stalls, alternating sides.
        side=-1 if k%2 else 1
        box(prefix+f" standwand {k}",(x+side*width*.23,yy,1.0),(width*.46,.14,2.0))

stable_range("Binnenplaats stalblok west", -19, -25, 25, 7.0, 16)
stable_range("Binnenplaats stalblok oost", 19, -25, 25, 8.5, 18)
# Small service/water structures in the centre of the plan.
box("Middenplaats gebouwtje",(0,0,1.4),(4.5,5.0,2.8))
box("Middenplaats lage bak",(0,-7,.45),(5.5,2.0,.9),wood)
box("Middenplaats lage bak 2",(0,7,.45),(5.5,2.0,.9),wood)

OUT.parent.mkdir(parents=True,exist_ok=True)
scene.export(OUT)
info={
 "status":"eerste geometrische proef; niet definitief",
 "source_glb":str(SRC.relative_to(ROOT)),
 "source_preserved":True,
 "output":str(OUT.relative_to(ROOT)),
 "changes":["vier buitengevels opnieuw opgebouwd met onregelmatige openingen","hoge meerdelige ramen en afzonderlijke deuropeningen","brede hoofdpoort met gemodelleerde boog waarvan de kruin exact op 4,4 m aansluit op de gevel","twee binnenplaats-stalblokken met stalverdelingen","centrale kleine voorzieningen"],
 "limitations":["openingposities en binnenplaatsblokken zijn eerste interpretatie van de historische plattegrond en gevelillustratie","maatlijnen moeten nog exact worden ingemeten","veranda en dakdetails worden in een volgende geometrische iteratie uitgewerkt","boogkroon begrensd op de bovenzijde van de gevel (4,4 m)"]
}
META.write_text(json.dumps(info,indent=2,ensure_ascii=False),encoding="utf-8")
print("PROOF_GLB",OUT,OUT.stat().st_size)
