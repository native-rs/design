from shapely.geometry import Polygon, Point, LineString, box
from shapely.affinity import rotate
from shapely.ops import unary_union

def platen(x,y,w,h,r=.34):
    return box(x+r,y+r,x+w-r,y+h-r).buffer(r,quad_segs=12)

def rail(pts,thickness):
    return LineString(pts).buffer(thickness/2,quad_segs=12,join_style="round",cap_style="round")

def smooth(geom,r=.15):
    return geom.buffer(-r,quad_segs=12).buffer(r,quad_segs=12)

def capsule(x,y,w,h):
    return rail([(x+h/2,y+h/2),(x+w-h/2,y+h/2)],h)

def body(shape,lo=-.30,hi=.26,color=0,r=.14):
    return shape,lo,hi,color,r

def inset(shape,lo=.17,hi=.29,color=1,r=.075):
    return shape,lo,hi,color,r

def peg(x,y,r=.29,lo=.1,hi=.40,color=1):
    return inset(Point(x,y).buffer(r,quad_segs=24),lo,hi,color,min(.09,r*.42))

native_form=rail([(3.95,2.10),(3.95,2.87),(3.25,3.57),(1.12,3.57),(.49,2.94),(.49,1.11),(1.14,.46),(2.80,.46)],1.00)
native_insert=rail([(3.60,.67),(4.02,1.19)],.86)
srez_t=platen(0,0,4.80,3.54,.46)
srez_d=Polygon([(3.86,-.25),(4.53,-.25),(1.00,3.8),(.34,3.8)])
srez_parts=sorted(srez_t.difference(srez_d).geoms,key=lambda g:g.centroid.x)
path_base=smooth(Polygon([(0,.83),(1.69,.83),(2.26,.19),(3.62,.19),(4.27,.83),(5.15,.83),(5.15,3.67),(0,3.67)]),.38)
bridge_base=smooth(Polygon([(0,3.42),(0,1.0),(.62,.27),(4.73,.27),(5.35,1.0),(5.35,3.42),(4.23,3.42),(4.23,1.42),(1.12,1.42),(1.12,3.42)]),.25)
run_arrow=smooth(Polygon([(0,.35),(1.93,.35),(4.74,2.00),(1.93,3.65),(0,3.65),(1.70,2.00)]),.27)
ctrl_outer=platen(0,0,4.73,3.47,.65)
ctrl_slots=[capsule(.54,y,3.66,.47) for y in (.60,1.51,2.42)]
shift_frame=platen(0,0,5.08,3.89,.59).difference(platen(.50,.52,3.97,2.84,.33))
web_frame=platen(0,0,5.22,3.70,.57).difference(platen(.49,1.17,4.22,2.03,.29))
diamond=rotate(platen(.31,.31,3.96,3.96,.68),45,origin=(2.29,2.29)).difference(rotate(platen(1.33,1.33,1.91,1.91,.37),45,origin=(2.29,2.29)))
MODELS={
"native":[body(native_form,-.36,.40,0,.24),body(native_insert,-.18,.32,1,.18)],
"srez":[body(srez_parts[0],-.30,.37,0,.17),body(srez_parts[1],-.36,.22,2,.15),inset(rail([(3.39,.66),(1.54,2.79)],.18),-.16,-.02,1,.052)],
"clip":[body(platen(0,0,3.31,3.15,.57),-.46,-.05,2,.18),body(smooth(Polygon([(.94,.59),(3.73,.59),(4.56,1.37),(4.56,4.11),(.94,4.11)]),.30),-.1,.39,0,.20),inset(capsule(1.63,3.14,2.25,.31),.30,.42,1,.10)],
"path":[body(path_base,-.35,.20,0,.24),body(platen(.40,1.49,4.31,1.91,.37),.02,.37,2,.15),inset(capsule(1.21,2.37,2.61,.39),.28,.43,1,.12)],
"flow":[body(rail([(.38,2.23),(.38,1.42),(1.04,.73),(4.10,.73),(4.65,1.19),(4.65,1.85)],.79),-.33,.34,0,.23),body(rail([(4.65,2.20),(4.65,2.94),(4.0,3.55),(1.04,3.55),(.39,2.99)],.79),-.30,.24,2,.21),peg(3.47,2.13,.37,-.14,.28)],
"shift":[body(shift_frame,-.38,.29,0,.20),body(platen(.67,.70,1.89,2.46,.28),-.21,.19,2,.13),body(platen(2.84,.70,1.54,1.01,.26),-.21,.34,1,.12),body(platen(2.84,1.99,1.54,1.17,.23),-.20,.15,2,.12)],
"ctrl":[body(ctrl_outer.difference(unary_union(ctrl_slots)),-.34,.30,0,.19),body(platen(.18,.18,4.37,3.11,.48),-.48,-.31,2,.11),peg(1.44,.835,.26,-.27,.34),peg(3.07,1.745,.26,-.27,.30,2),peg(2.47,2.655,.26,-.27,.34)],
"run":[body(run_arrow,-.33,.34,0,.24),body(capsule(3.04,3.30,1.67,.51),-.27,.43,1,.13)],
"hub":[body(platen(0,0,2.42,3.93,.50),-.35,.25,0,.24),body(platen(2.76,0,1.78,1.80,.49),-.21,.38,1,.20),body(platen(2.76,2.13,1.78,1.80,.49),-.35,.14,2,.22),peg(1.19,1.88,.47,.12,.43,2)],
"bridge":[body(bridge_base,-.37,.35,0,.22),body(capsule(1.47,2.26,2.43,.57),-.35,.13,1,.16)],
"sdk":[body(rotate(platen(0,0,2.60,1.48,.37),-16,origin=(1,1)),-.37,.18,2,.17),body(rotate(platen(2.18,1.24,2.48,1.61,.37),-16,origin=(3,2)),-.25,.30,0,.18),body(rotate(platen(.71,2.87,2.52,1.13,.31),-16,origin=(2,3)),-.22,.28,1,.16)],
"design":[body(diamond,-.34,.38,0,.20),body(rotate(platen(1.64,1.64,1.29,1.29,.31),45,origin=(2.29,2.29)),-.15,.45,1,.18)],
"website":[body(web_frame,-.34,.29,0,.16),body(platen(.67,1.35,2.45,1.66,.29),-.29,.26,2,.14),body(platen(3.32,1.35,1.22,1.66,.27),-.23,.16,2,.13),peg(.84,.59,.19,.20,.43)],
"benchmarks":[body(platen(.12,2.41,1.07,1.45,.29),-.35,.24,2,.15),body(platen(1.54,1.67,1.07,2.22,.29),-.35,.38,0,.15),body(platen(2.96,.25,1.07,3.61,.29),-.35,.50,1,.16)],
}
