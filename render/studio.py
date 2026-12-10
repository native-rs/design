import os
os.environ.setdefault("LP_NUM_THREADS","6")

import math
import moderngl as gl
import mapbox_earcut as ear
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from shapely.geometry.polygon import orient

from objects import MODELS

SIZE=(1056,832)
G=gl.create_standalone_context(backend="egl")
G.enable(gl.DEPTH_TEST)
MS=G.framebuffer([G.renderbuffer(SIZE,components=4,samples=4)],G.depth_renderbuffer(SIZE,samples=4))
SCREEN=G.framebuffer([G.texture(SIZE,4)])
PROG=G.program(vertex_shader="""
#version 330
uniform mat3 turn;
in vec3 xyz;
in vec3 n;
in float material;
out vec3 normal;
out vec3 local;
flat out float designMaterial;
void main(){
    vec3 cam=turn*xyz;
    normal=turn*n;
    local=xyz;
    designMaterial=material;
    gl_Position=vec4(cam.x/3.17,cam.y/2.50,-cam.z*.25,1.);
}
""",fragment_shader="""
#version 330
in vec3 normal;
in vec3 local;
flat in float designMaterial;
out vec4 color;
float gloss(vec3 ref,vec3 key,float exponent){
  return pow(max(dot(ref,normalize(key)),0.),exponent);
}
void main() {
  vec3 n=normalize(normal);
  vec3 view=vec3(0.,0.,1.);
  vec3 sky=normalize(vec3(-.72,.69,.8));
  vec3 fill=normalize(vec3(.76,-.28,.6));
  vec3 bounce=normalize(vec3(-.46,-.84,.12));
  vec3 reflection=reflect(-view,n);
  float large=max(dot(n,sky),0.);
  float other=max(dot(n,fill),0.);
  float grazing=pow(1.-max(dot(n,view),0.),2.2);
  float soft=gloss(reflection,vec3(-.57,.61,.8),13.);
  float whiteCard=gloss(reflection,vec3(.65,.39,.82),21.);
  float kick=gloss(reflection,vec3(.3,-.82,.35),14.);
  float radiant=.54+.25*large+.105*other+.035*max(dot(n,bounce),0.);
  vec3 alabaster=vec3(.935,.929,.904);
  vec3 pigment=designMaterial<.5 ? alabaster : (designMaterial<1.5 ? vec3(.91,.42,.201) : vec3(.318,.374,.39));
  vec3 finalColor=pigment*radiant;
  finalColor+= vec3(.11,.107,.099)*soft + vec3(.16,.16,.164)*whiteCard;
  finalColor+= vec3(.062,.066,.071)*(kick+grazing*.47);
  if(designMaterial>.5&&designMaterial<1.5){
    finalColor+=vec3(.08,.069,.042)*soft + vec3(.13,.111,.075)*whiteCard;
  }
  color=vec4(clamp(finalColor,0.,.985),1.);
}
""")

def mats(x,y,z):
    a,b,c=math.cos(x),math.cos(y),math.cos(z)
    d,e,f=math.sin(x),math.sin(y),math.sin(z)
    return np.array([[c,-f,0],[f,c,0],[0,0,1]])@np.array([[b,0,e],[0,1,0],[-e,0,b]])@np.array([[1,0,0],[0,a,-d],[0,d,a]])

def polygon_members(shape):
    return [shape] if shape.geom_type=="Polygon" else [g for g in shape.geoms if g.geom_type=="Polygon" and g.area>.05]

def make_loop(ring,pivot,scale,interval_count):
    points=np.array([ring.interpolate(i/interval_count,normalized=True).coords[0] for i in range(interval_count)])
    return (points-pivot)*np.array([scale,-scale])

def normalized(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-10)

def mesh(key):
    params=MODELS[key]
    limits=np.array([geo.bounds for geo,*_ in params])
    low=limits[:,:2].min(axis=0)
    high=limits[:,2:].max(axis=0)
    pivot=(low+high)*.5
    scale=(4.12 if key in {"native","design","ctrl"} else 4.52)/float(max(high-low))
    out=[]
    for shape,zlo,zhi,material,bevel in params:
        for poly in polygon_members(shape):
            poly=orient(poly,sign=1)
            r=min(bevel,(zhi-zlo)*.32)
            while r>.008:
                e=poly.buffer(-r,quad_segs=12)
                if e.geom_type=="Polygon" and not e.is_empty and len(e.interiors)==len(poly.interiors):
                    break
                r*=.7
            rings=[]
            heights=[(r,zlo),(.63*r,zlo+.10*r),(.21*r,zlo+.36*r),(0,zlo+.88*r),
                     (0,zhi-.92*r),(.19*r,zhi-.42*r),(.60*r,zhi-.12*r),(r,zhi)]
            for offset,z in heights:
                q=orient(poly.buffer(-offset,quad_segs=12),sign=1)
                outlines=[q.exterior,*q.interiors]
                current=[]
                for l,outline in enumerate(outlines):
                    n=140 if l==0 else 96
                    xy=make_loop(outline,pivot,scale,n)
                    if rings:
                        prev=rings[-1][l][0,:2]
                        i=np.argmin(((xy-prev)**2).sum(axis=1))
                        xy=np.roll(xy,-i,axis=0)
                    current.append(np.column_stack((xy,np.full(n,z))))
                rings.append(current)

            def emit(points,norms):
                out.extend((*p,*n,material) for p,n in zip(points,norms))

            strip_normals=[]
            for bottom, top in zip(rings,rings[1:]):
                across=[]
                for a,b in zip(bottom,top):
                    normals=np.cross(b-a,np.roll(a,-1,axis=0)-a)
                    across.append(normalized(normals+np.roll(normals,1,axis=0)))
                strip_normals.append(across)
            for s,(bottom,top) in enumerate(zip(rings,rings[1:])):
                for k,(a,b) in enumerate(zip(bottom,top)):
                    n=strip_normals[s][k]
                    na=normalized(n+strip_normals[s-1][k]) if s>0 else normalized(n+np.array([0,0,-1]))
                    nb=normalized(n+strip_normals[s+1][k]) if s+1<len(strip_normals) else normalized(n+np.array([0,0,1]))
                    for i in range(len(a)):
                        j=(i+1)%len(a)
                        emit((a[i],b[i],a[j],a[j],b[i],b[j]),(na[i],nb[i],na[j],na[j],nb[i],nb[j]))
            for rings_end,dir_ in ((rings[0],-1),(rings[-1],1)):
                count=np.cumsum([len(x) for x in rings_end],dtype="uint32")
                points=np.concatenate(rings_end)
                indices=ear.triangulate_float32(np.ascontiguousarray(points[:,:2],dtype="f4"),count)
                emit(points[indices],[(0,0,dir_)]*len(indices))
    return np.asarray(out,dtype="f4")

def model(key):
    b=G.buffer(mesh(key).tobytes())
    return G.simple_vertex_array(PROG,b,"xyz","n","material"),b

def draw_object(vao,phase=0.):
    x=math.radians(-18+2.6*math.sin(phase))
    y=math.radians(-25+9.0*math.cos(phase))
    z=math.radians(-8.5)
    MS.use()
    G.viewport=(0,0,*SIZE)
    MS.clear(0,0,0,0,depth=1)
    PROG["turn"].write(np.ascontiguousarray(mats(x,y,z).T,dtype="f4").tobytes())
    vao.render(gl.TRIANGLES)
    G.copy_framebuffer(SCREEN,MS)
    return Image.frombytes("RGBA",SIZE,SCREEN.read(components=4,alignment=1)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)

def texture(size):
    w,h=size
    y,x=np.mgrid[0:h,0:w]
    amb=249.2+3.0*np.exp(-((x-w*.25)/(w*.65))**2-((y-h*.13)/(h*.65))**2)-4.5*y/h
    buf=np.stack([amb+.4,amb-.35,amb-2.65],axis=-1).clip(0,255).astype("uint8")
    return Image.fromarray(buf).convert("RGBA")

def shadow(canvas,coords,amount=34,softness=19):
    sh=Image.new("RGBA",canvas.size)
    ImageDraw.Draw(sh).ellipse(coords,fill=(59,44,31,amount))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(softness)))

def placed(canvas,image,box):
    image.thumbnail((box[2],box[3]),Image.Resampling.LANCZOS)
    canvas.alpha_composite(image,(box[0]+(box[2]-image.width)//2,box[1]+(box[3]-image.height)//2))

def rect_logo(vao,path,key):
    obj=draw_object(vao)
    visible=obj.crop(obj.getchannel("A").getbbox())
    image=texture((512,512))
    shadow(image,(118,372,403,412),44,25)
    placed(image,visible,(51,34,410,405))
    image.convert("RGB").save(path/"logo.png",optimize=True)
    if key=="native":
        image.convert("RGB").save(path/"avatar.png",optimize=True)

