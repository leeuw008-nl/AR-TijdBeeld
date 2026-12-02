#!/usr/bin/env python3
"""Maak een zelfstandige, maatvaste-waar-mogelijk vormstudie van het privaat.
Alle afgeleide/geschematiseerde onderdelen worden in metadata benoemd.
Het bron-GLB en de app-assets worden niet geopend of gewijzigd.
"""
from pathlib import Path
import json, math
import numpy as np
import trimesh

ROOT=Path(__file__).resolve().parents[1]
SPEC=ROOT/"historische-bronnen/ommerschans/privaat_mestbak_geometrie.json"
OUT=ROOT/"output/proof/privaat_3_cabines_proef.glb"
META=ROOT/"output/proof/privaat_3_cabines_proef.json"
spec=json.loads(SPEC.read_text(encoding="utf-8"))
p=spec["privaat"]; d=p["doorsnede"]
W=float(p["buitenmaat"]["x"]); D=float(p["buitenmaat"]["y"])
low=float(d["verticale_maten_m"]["lage_dakzijde"])
high=float(d["verticale_maten_m"]["hoge_dakzijde"])
roof_run=float(d["dak_afleiding_uit_afbeelding"]["horizontale_projectie_m"])
roof_thick=.07  # uitsluitend visualisatie-aanname; niet historisch bemaat
front_lean=.08  # circa 8 cm naar voren bovenaan; afgeleid uit de zichtbare scheefstand in de doorsnede, niet bemaat
wall_thick=.12  # uitsluitend visualisatie-aanname; niet historisch bemaat
# Lokaal assenstelsel: x = 3,65 m breedte; y = diepte.
# Doorsnede toont 1,86 m dakprojectie boven een cabineblok van 1,75 m.
# Dakoverstek wordt symmetrisch verdeeld als visualisatie-aanname.
overhang=max(0.0,(roof_run-D)/2)
y0=-D/2; y1=D/2
roof_y0=y0-overhang; roof_y1=y1+overhang
scene=trimesh.Scene()
stone=trimesh.visual.material.SimpleMaterial(name="wand proef",diffuse=[170,158,137,255])
roofmat=trimesh.visual.material.SimpleMaterial(name="dak proef",diffuse=[92,76,61,255])
def add_box(name,center,size,mat=stone):
    m=trimesh.creation.box(extents=size); m.apply_translation(center)
    m.visual=trimesh.visual.TextureVisuals(material=mat)
    scene.add_geometry(m,geom_name=name,node_name=name)
def sloped_wall(name,x0,x1,yy0,yy1,thick,zlow,zhigh):
    # Wandvlak met bovenkant die lineair met y stijgt.
    verts=np.array([[x0,yy0,0],[x1,yy0,0],[x1,yy1,0],[x0,yy1,0],
                    [x0,yy0,zlow],[x1,yy0,zlow],[x1,yy1,zhigh],[x0,yy1,zhigh]],float)
    faces=np.array([[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],
                    [3,0,4],[3,4,7],[4,5,6],[4,6,7],[0,3,2],[0,2,1]])
    m=trimesh.Trimesh(vertices=verts,faces=faces,process=True)
    m.visual=trimesh.visual.TextureVisuals(material=stone)
    scene.add_geometry(m,geom_name=name,node_name=name)
# Buitenwanden. De wanddikte is een expliciete visualisatie-aanname.
sloped_wall("Privaat zijwand links",-W/2,-W/2+wall_thick,y0,y1,wall_thick,low,high)
sloped_wall("Privaat zijwand rechts",W/2-wall_thick,W/2,y0,y1,wall_thick,low,high)
# Voorwand helt naar voren: de bovenzijde staat circa 8 cm vóór de voet.
# Achterwand volgt de hoge dakzijde. De voorwaartse verplaatsing is een
# pixelafleiding uit de doorsnede, geen expliciet bemate maat.
def add_end_wall(name, y_bottom, y_top, z_top):
    verts=np.array([
        [-W/2,y_bottom,0],[W/2,y_bottom,0],
        [W/2,y_bottom+wall_thick,0],[-W/2,y_bottom+wall_thick,0],
        [-W/2,y_top,z_top],[W/2,y_top,z_top],
        [W/2,y_top+wall_thick,z_top],[-W/2,y_top+wall_thick,z_top]
    ],float)
    faces=np.array([[0,1,5],[0,5,4],[1,2,6],[1,6,5],
                    [2,3,7],[2,7,6],[3,0,4],[3,4,7],
                    [4,5,6],[4,6,7],[0,3,2],[0,2,1]])
    m=trimesh.Trimesh(vertices=verts,faces=faces,process=True)
    m.visual=trimesh.visual.TextureVisuals(material=stone)
    scene.add_geometry(m,geom_name=name,node_name=name)
add_end_wall("Privaat voorwand hellend",y0,y0-front_lean,low)
add_end_wall("Privaat achterwand",y1,y1,high)
# Twee scheidingswanden op de uit de plattegrondpixelverhouding afgeleide posities.
# De verhoudingen zijn indicatief; wanddikte is niet bemaat.
x_left=-W/2
for i,frac in enumerate([147/422,278/422],1):
    x=x_left+W*frac
    # Bovenzijde volgt het schuine dak; wanden lopen over de diepte.
    verts=np.array([[x-wall_thick/2,y0,0],[x+wall_thick/2,y0,0],
                    [x+wall_thick/2,y1,0],[x-wall_thick/2,y1,0],
                    [x-wall_thick/2,y0,low],[x+wall_thick/2,y0,low],
                    [x+wall_thick/2,y1,high],[x-wall_thick/2,y1,high]],float)
    faces=np.array([[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],
                    [3,0,4],[3,4,7],[4,5,6],[4,6,7],[0,3,2],[0,2,1]])
    m=trimesh.Trimesh(vertices=verts,faces=faces,process=True)
    m.visual=trimesh.visual.TextureVisuals(material=stone)
    scene.add_geometry(m,geom_name=f"Privaat scheidingswand {i}",node_name=f"Privaat scheidingswand {i}")
# Hellend dakvlak met dikte via extrusie van een vierhoekig volume.
v=np.array([[-W/2,roof_y0,low], [W/2,roof_y0,low],
            [W/2,roof_y1,high],[-W/2,roof_y1,high]],float)
n=np.cross(v[1]-v[0],v[3]-v[0]); n=n/np.linalg.norm(n)
vv=np.vstack([v,v+n*roof_thick])
ff=np.array([[0,1,2],[0,2,3],[4,6,5],[4,7,6],[0,4,5],[0,5,1],
             [1,5,6],[1,6,2],[2,6,7],[2,7,3],[3,7,4],[3,4,0]])
rm=trimesh.Trimesh(vertices=vv,faces=ff,process=True)
rm.visual=trimesh.visual.TextureVisuals(material=roofmat)
scene.add_geometry(rm,geom_name="Privaat enkel hellend dak",node_name="Privaat enkel hellend dak")
OUT.parent.mkdir(parents=True,exist_ok=True)
scene.export(OUT)
info={
 "status":"afzonderlijke vormstudie; geen definitieve reconstructie",
 "bron":"gebruiker-aangeleverde doorsnede plus plattegrondmaten in privaat_mestbak_geometrie.json",
 "buitenmaat_cabineblok_m":{"breedte":W,"diepte":D},
 "verticale_dakhoogten_m":{"lage_zijde":low,"hoge_zijde":high},
 "dakprojectie_m":roof_run,
 "voorwand_bovenrand_voorwaartse_verplaatsing_m":front_lean,
 "dakhelling_graden":round(math.degrees(math.atan2(high-low,roof_run)),2),
 "daklengte_m":round(math.hypot(roof_run,high-low),3),
 "schematische_aannames":{"wanddikte_m":wall_thick,"dakdikte_m":roof_thick,"dakoverstek_verdeling":"symmetrisch; afgeleid uit dakprojectie 1,86 m versus cabineblokdiepte 1,75 m","scheidingswandposities":"benaderd uit pixelverhoudingen van de plattegronduitsnede","voorwandhelling":"bovenrand circa 0,08 m naar voren ten opzichte van de voet; afgeleid uit zichtbare scheefstand in de doorsnede, niet expliciet bemaat"},
 "niet_gemodelleerd_als_exact":"deurconstructie, toiletpotten en afvoer; daarvoor zijn maatvaste 3D-details niet uit de beschikbare bron af te leiden",
 "bron_glb_gewijzigd":False,
 "output":str(OUT.relative_to(ROOT))
}
META.write_text(json.dumps(info,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps(info,ensure_ascii=False))
