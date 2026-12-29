"""Rebuilds Suede.blend.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py
"""
import bpy, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE))
MATERIALS = [('Suede', (.34, .195, .105)), ('Dark suede', (.105, .055, .030))]   # name, colour


def make(name,tex,maps):
    m=bpy.data.materials.new(name); m.use_nodes=True; T=m.node_tree; N=T.nodes; L=T.links.new; b=N['Principled BSDF']; x=[0]
    class K: pass
    k=K(); k.m,k.b,k.L,k.N=m,b,L,N
    def n(t,**kw):
        q=N.new('ShaderNode'+t); x[0]+=1; q.location=(-2400+(x[0]%8)*240,500-(x[0]//8)*330)
        for a,v in kw.items(): setattr(q,a,v)
        return q
    def put(v,s):
        if isinstance(v,(int,float)): s.default_value=v
        elif isinstance(v,tuple): s.default_value=(*v,1) if len(s.default_value)==4 else v
        else: L(v,s)
    def math(op,*a,clamp=False):
        q=n('Math',operation=op,use_clamp=clamp); [put(v,q.inputs[i]) for i,v in enumerate(a)]; return q.outputs[0]
    def rng(v,a,c,d,e): q=n('MapRange'); [put(w,q.inputs[i]) for i,w in enumerate((v,a,c,d,e))]; return q.outputs[0]
    def mix(f,a,c,mode='MIX'): q=n('Mix',data_type='RGBA',blend_type=mode); put(f,q.inputs[0]); put(a,q.inputs[6]); put(c,q.inputs[7]); return q.outputs[2]
    def att(a): q=n('Attribute',attribute_name=a); return q.outputs[2]
    def noise(v,sc,det=4,r=.6): q=n('TexNoise'); put(v,q.inputs['Vector']); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=r; return q.outputs[0]
    def mp(v,rot,sc): q=n('Mapping'); put(v,q.inputs[0]); q.inputs[2].default_value=(0,0,rot); q.inputs[3].default_value=sc; return q.outputs[0]
    def img(kind,v,box=0):
        q=n('TexImage'); q.image=bpy.data.images.load(f'{maps}/{tex}_{kind}.jpg',check_existing=True); q.image.colorspace_settings.name='sRGB' if kind=='Color' else 'Non-Color'; put(v,q.inputs[0])
        if box: q.projection='BOX'; q.projection_blend=box
        return q.outputs[0]
    def hsv(c,s,v): q=n('HueSaturation'); q.inputs['Saturation'].default_value=s; q.inputs['Value'].default_value=v; put(c,q.inputs['Color']); return q.outputs[0]
    def bump(h,dist,st=1.,nrm=None):
        q=n('Bump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=dist; put(h,q.inputs['Height'])
        if nrm is not None: L(nrm,q.inputs['Normal'])
        return q.outputs[0]
    k.n,k.put,k.math,k.rng,k.mix,k.att,k.noise,k.mp,k.img,k.hsv,k.bump=n,put,math,rng,mix,att,noise,mp,img,hsv,bump
    k.ob=n('TexCoord').outputs['Object']; k.uv=n('UVMap',uv_map='UVMap').outputs[0]; return k


def dirty(k,c,r,col=(.17,.125,.08),amt=.8):
    g=k.math('MULTIPLY',k.att('grime'),k.rng(k.noise(k.ob,6,8,.7),.3,.7,.25,1.)); return k.mix(k.math('MULTIPLY',g,amt),c,col),k.mix(g,r,(.95,.95,.95))


def suede(name,dye):
    k=make(name,'',''); q=k.n('RGB',label='Suede colour',name='Suede colour'); q.outputs[0].default_value=(*dye,1); d=q.outputs[0]; mul=lambda c,t:k.mix(1.,c,t,'MULTIPLY')
    brushed=k.noise(k.uv,11,5,.62); fine=k.noise(k.uv,700,3,.6); hairs=k.noise(k.mp(k.uv,.6,(240,2600,1)),1,3,.6); hide=k.noise(k.uv,2.6,4)   # patches brushed one way or the other, the nap, single hairs, and the hide itself
    c=k.mix(k.rng(brushed,.40,.60,0,1),mul(d,(.74,.70,.67)),mul(d,(1.14,1.15,1.17))); c=k.mix(k.rng(fine,.30,.70,.55,0),c,mul(c,(.55,.50,.47))); c=k.mix(k.rng(hairs,.55,.75,0,.30),c,mul(c,(1.45,1.45,1.45))); c=k.mix(k.rng(hide,.35,.68,0,.45),c,mul(c,(.72,.68,.64))); c=k.mix(k.math('MULTIPLY',k.att('tone'),.25),c,mul(c,(.65,.6,.55)))
    wear=k.math('MULTIPLY',k.att('wear'),k.rng(k.noise(k.uv,18,6,.7),.32,.62,.45,1.)); c=k.mix(k.math('MULTIPLY',wear,.75),c,mul(d,(.42,.36,.33))); c=k.mix(k.math('MULTIPLY',k.att('edge'),.6),c,mul(d,(.35,.31,.28))); c=k.mix(k.math('MULTIPLY',k.att('cavity'),.7),c,mul(d,(.25,.22,.20)))
    r=k.mix(k.math('MULTIPLY',wear,.8),(.95,.95,.95),(.52,.52,.52)); c,r=dirty(k,c,r,(.14,.10,.065),.55); c=k.mix(k.math('MULTIPLY',k.att('damp'),.65),c,mul(d,(.30,.27,.25))); c=k.mix(k.math('MULTIPLY',k.att('soot'),.9),c,(.014,.013,.012))
    k.L(c,k.b.inputs['Base Color']); k.L(r,k.b.inputs['Roughness']); k.b.inputs['Specular IOR Level'].default_value=.14; k.L(k.rng(wear,0,1,.42,.08),k.b.inputs['Sheen Weight']); k.b.inputs['Sheen Roughness'].default_value=.45; k.L(mul(d,(1.8,1.8,1.8)),k.b.inputs['Sheen Tint'])
    b=k.n('Bump'); b.inputs['Distance'].default_value=.0009; k.L(k.rng(wear,0,1,1.,.35),b.inputs['Strength']); k.L(k.math('ADD',k.math('MULTIPLY',fine,.7),k.math('MULTIPLY',hairs,.3)),b.inputs['Height']); k.L(k.bump(brushed,.0022,.35),b.inputs['Normal']); k.L(b.outputs[0],k.b.inputs['Normal']); return k.m


bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.preferences.filepaths.save_version = 0
for name, colour in MATERIALS: m = suede(name, colour); m.asset_mark(); m.use_fake_user = True; m.diffuse_color = (*colour, 1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'Suede.blend'), compress=True, relative_remap=True); print('MADE Suede.blend', len(bpy.data.images), 'images')
