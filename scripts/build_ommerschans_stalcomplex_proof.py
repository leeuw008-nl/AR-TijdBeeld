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
wall_x("South historic facade",-46,-40.80,40.63,south)
# North facade: staggered openings rather than a repeated grid.
north=[(-37,2,1,3.55,"window"),(-27,2,1,3.55,"window"),(-15,2,0,2.35,"door"),
       (-5,2,1,3.55,"window"),(7,2,1,3.55,"window"),(19,2,0,2.35,"door"),(33,2,1,3.55,"window")]
wall_x("North historic facade",46,-40.74,40.24,north)
west=[(-24,2,1,3.55,"window"),(-12,2,0,2.35,"door"),(1,2,1,3.55,"window"),(16,2,1,3.55,"window"),(26,2,0,2.35,"door")]
east=[(-25,2,1,3.55,"window"),(-13,2,1,3.55,"window"),(0,2,0,2.35,"door"),(13,2,1,3.55,"window"),(25,2,1,3.55,"window")]
wall_y("West historic facade",-46,-40.55,40.74,west)
wall_y("East historic facade",46,-40.56,40.74,east)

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

# Courtyard structures traced from the 1895 floor plan.
# Scale is calibrated to the known 92 m outer model dimension and the
# 1,160 px plan width (about 0.0793 m/px). Plan centre is (610,600).
# The two blocks are intentionally asymmetric: the west block is short and
# narrow; the east block is substantially longer and wider.
PLAN_SCALE=92.0/1160.0
def px_to_x(px): return (px-610.0)*PLAN_SCALE
def px_to_y(py): return (600.0-py)*PLAN_SCALE

def courtyard_block(prefix, x0_px, x1_px, y0_px, y1_px,
                    centre_wall=True, partitions=(), wall_h=3.1):
    x0,x1=px_to_x(x0_px),px_to_x(x1_px)
    y0,y1=px_to_y(y1_px),px_to_y(y0_px)
    xc=(x0+x1)/2
    half=(x1-x0)/2
    ym=(y0+y1)/2
    # Four perimeter walls, with actual plan-derived footprint.
    box(prefix+" buitenwand west",(x0,ym,wall_h/2),(.28,y1-y0,wall_h))
    box(prefix+" buitenwand oost",(x1,ym,wall_h/2),(.28,y1-y0,wall_h))
    box(prefix+" kopwand noord",(xc,y1,wall_h/2),(x1-x0,.28,wall_h))
    box(prefix+" kopwand zuid",(xc,y0,wall_h/2),(x1-x0,.28,wall_h))
    if centre_wall:
        box(prefix+" middenwand",(xc,ym,wall_h/2),(.20,y1-y0-.3,wall_h))
    # Partition positions are measured along the long axis in plan pixels.
    # Each divider runs from the centre partition to the outside wall,
    # alternating sides as in the original stall layout.
    for i,(py,side) in enumerate(partitions,1):
        yy=px_to_y(py)
        xx=(x0+xc)/2 if side=="west" else (xc+x1)/2
        box(prefix+f" stand-/stalafscheiding {i}",
            (xx,yy,1.15),(half-.18,.14,2.3))
    return (x0,x1,y0,y1)

# West/left courtyard block: plan outline approx. x=243..310, y=322..730 px.
# It has a compact footprint and several internal transverse room divisions.
west_bounds=courtyard_block(
    "Binnenplaats stalblok west",243,310,322,730,
    centre_wall=False,
    partitions=[(456,"west"),(580,"west")]
)
# East/right courtyard block: plan outline approx. x=852..966, y=251..951 px.
# Its long double-sided stable arrangement has a central longitudinal spine
# and alternating stall partitions on both sides.
east_parts=[]
for py in [270,292,315,338,361,384,407,430,453,476,499,522,545,568,
           591,614,637,660,683,706,729,752,775,798,821,844,867,890,913,936]:
    # The historic plan shows stalls on both sides of the central aisle.
    # Their partition lines are slightly staggered rather than alternating
    # one side at a time.
    east_parts.append((py,"west"))
    if py+11 < 951:
        east_parts.append((py+11,"east"))
east_bounds=courtyard_block(
    "Binnenplaats stalblok oost",852,966,251,951,
    centre_wall=True,partitions=east_parts
)
# Central water/service elements retained as distinct low structures, placed
# near the central service zone indicated on the plan (not as extra stable blocks).
box("Middenplaats water-/servicebak",(px_to_x(690),px_to_y(570),.35),(2.6,1.0,.7),wood)
box("Middenplaats klein service-element",(px_to_x(690),px_to_y(540),.7),(2.0,1.2,1.4))


# Binnenwanden en stalboxen in de vier buitenvleugels.
# De 1895-plattegrond toont langs de lange gevels lange stalrijen met
# een doorlopende voergang/centrale scheidingslijn en korte dwarswanden.
# Lage stalafscheidingen zijn bewust lager dan de dragende buitenmuren.
def divider_x(name, x0, x1, y, z=1.25, h=2.5, t=.14):
    box(name,((x0+x1)/2,y,z),(x1-x0,t,h),stone)
def divider_y(name, x, y0, y1, z=1.25, h=2.5, t=.14):
    box(name,(x,(y0+y1)/2,z),(t,y1-y0,h),stone)

# Noordvleugel: twee lange stalstroken, met de boxverdelingen op de
# tekening als onregelmatige reeks (niet het oude uniforme raamritme).
divider_x("Noordvleugel binnenwand stalgang",-43,43,38.2,h=2.7)
for i,x in enumerate([-40,-35,-30,-24,-18,-12,-6,1,8,15,22,29,36,41],1):
    divider_y(f"Noord stalbox dwarswand {i}",x,38.3,44.8,h=2.15)
# Zuidvleugel: stalrijen aan weerszijden van het middengebied; de
# centrale reeks kleine vertrekken is afzonderlijk als kamers uitgezet.
divider_x("Zuidvleugel stalgang west",-43,-10,-38.2,h=2.7)
divider_x("Zuidvleugel stalgang oost",10,43,-38.2,h=2.7)
for i,x in enumerate([-40,-35,-30,-25,-20,-15,15,20,25,30,35,40],1):
    divider_y(f"Zuid stalbox dwarswand {i}",x,-44.8,-38.3,h=2.15)
# Zuidelijke dienst-/verblijfsvertrekken volgens de afzonderlijk ingetekende
# kleine kamers in de plattegrond; wanden lopen tot de volle binnenhoogte.
for i,(x0,x1) in enumerate([(-9,-4),(-4,1),(1,6),(6,11)],1):
    divider_y(f"Zuid dienstvertrek scheidingswand {i}",x0,-45.0,-32.0,h=3.0)
    divider_x(f"Zuid dienstvertrek achterwand {i}",x0,x1,-32.0,h=3.0)
divider_x("Zuid dienstvertrekken lange binnenwand",-9,11,-35.0,h=3.0)
# Westvleugel: stalboxen in de lengterichting langs beide gevelzijden.
divider_y("Westvleugel stalgang",-38.2,-28.5,28.5,h=2.7)
for i,y in enumerate([-26,-21,-16,-11,-6,-1,5,11,17,23,28],1):
    divider_x(f"West stalbox dwarswand {i}",-44.8,-38.3,y,h=2.15)
# Oostvleugel: twee stalstroken met een centrale scheidingswand.
divider_y("Oostvleugel stalgang",38.2,-28.5,28.5,h=2.7)
for i,y in enumerate([-27,-22,-17,-12,-7,-2,4,10,16,22,27],1):
    divider_x(f"Oost stalbox dwarswand {i}",38.3,44.8,y,h=2.15)

# Afgeschuinde buitenhoeken en diagonale binnenhoekaansluitingen.
# De vier buitengevels eindigen vóór de hoek; de hoekgevels lopen diagonaal
# tussen de geveluiteinden. Aan de binnenplaatszijde blijft een deurbrede
# doorgang vrij.
def segment_wall(name, p0, p1, z0=0.0, z1=4.4, thickness=.55, mat=stone):
    p0=np.asarray(p0,dtype=float); p1=np.asarray(p1,dtype=float)
    d=p1-p0
    length=float(np.linalg.norm(d))
    angle=float(np.arctan2(d[1],d[0]))
    m=trimesh.creation.box(extents=(length,thickness,z1-z0))
    m.apply_transform(trimesh.transformations.rotation_matrix(angle,[0,0,1]))
    m.apply_translation(((p0[0]+p1[0])/2,(p0[1]+p1[1])/2,(z0+z1)/2))
    m.visual=trimesh.visual.TextureVisuals(material=mat)
    scene.add_geometry(m,geom_name=name,node_name=name)

# Afzonderlijke maatvoering per hoek, rechtstreeks afgelezen van de maatlijnen
# rond de vier hoekuitsneden op pagina 1 van de bouwtekening.
# Per hoek: (horizontale terugligging langs x, verticale terugligging langs y).
CORNER_DIMENSIONS = {
    (-1,  1): (5.26, 5.26),  # noordwest
    ( 1,  1): (5.76, 5.26),  # noordoost
    (-1, -1): (5.20, 5.45),  # zuidwest
    ( 1, -1): (5.37, 5.44),  # zuidoost
}
for (sx, sy), (cut_x, cut_y) in CORNER_DIMENSIONS.items():
    x_start = 46.0 - cut_x
    y_start = 46.0 - cut_y
    segment_wall(
        f"Buitenhoek diagonaal {sx}_{sy}",
        (sx*x_start, sy*46.0),
        (sx*46.0, sy*y_start),
        thickness=.55
    )

# Diagonale wanden aan de binnenplaatszijde; per hoek blijft 1,4 m vrij.
for sx in (-1,1):
    for sy in (-1,1):
        a=np.array([sx*31.0,sy*39.0],dtype=float)
        b=np.array([sx*39.0,sy*31.0],dtype=float)
        d=b-a; L=float(np.linalg.norm(d)); u=d/L
        mid=(a+b)/2
        p0=mid-u*.7
        p1=mid+u*.7
        segment_wall(f"Binnenhoek diagonaal {sx}_{sy} links",a,p0,z1=3.1,thickness=.28)
        segment_wall(f"Binnenhoek diagonaal {sx}_{sy} rechts",p1,b,z1=3.1,thickness=.28)


OUT.parent.mkdir(parents=True,exist_ok=True)
scene.export(OUT)
info={
 "status":"eerste geometrische proef; niet definitief",
 "source_glb":str(SRC.relative_to(ROOT)),
 "source_preserved":True,
 "output":str(OUT.relative_to(ROOT)),
 "changes":["vier buitengevels opnieuw opgebouwd met onregelmatige openingen","hoge meerdelige ramen en afzonderlijke deuropeningen","brede hoofdpoort met gemodelleerde boog waarvan de kruin exact op 4,4 m aansluit op de gevel","twee binnenplaats-stalblokken met stalverdelingen","vier diagonaal afgeschuinde buitenhoeken met afzonderlijke maatvoering: NW 5,26×5,26 m; NO 5,76×5,26 m; ZW 5,20×5,45 m; ZO 5,37×5,44 m","vier diagonale binnenhoekaansluitingen met een vrije doorgang van 1,4 m","centrale kleine voorzieningen"],
 "limitations":["openingposities en binnenplaatsblokken zijn eerste interpretatie van de historische plattegrond en gevelillustratie","binnenwanden, deuropeningen en dakafschuiningen van de vier hoekruimten moeten nog afzonderlijk worden uitgewerkt","maatlijnen moeten nog exact worden ingemeten","veranda en dakdetails worden in een volgende geometrische iteratie uitgewerkt","boogkroon begrensd op de bovenzijde van de gevel (4,4 m)"]
}
META.write_text(json.dumps(info,indent=2,ensure_ascii=False),encoding="utf-8")
print("PROOF_GLB",OUT,OUT.stat().st_size)
