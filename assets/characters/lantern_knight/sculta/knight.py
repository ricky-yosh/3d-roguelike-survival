"""Build a multipart Lantern Knight in meters. Run python3 knight.py from this directory."""
import argparse
from math import cos, sin, pi
from pathlib import Path
import subprocess, json, struct, tempfile

palette = {
    'plate': ('a9b6cd', .52, .31), 'edge': ('e6eeff', .48, .29),
    'steel': ('45536d', .48, .39), 'gold': ('f7b54e', .55, .32),
    'bronze': ('a65c27', .48, .38), 'night': ('101328', .1, .64),
    'ocean': ('10485c', .12, .58), 'azure': ('216278', .13, .52),
    'leather': ('69372a', .08, .58), 'sole': ('321d23', .09, .58),
    'scarlet': ('dc2534', 0, .65), 'wine': ('90182b', 0, .66),
    'flame': ('ff9818', .05, .26), 'light': ('ffdb65', .1, .25)
}
parts = {}
code = ['units("m")','pivot("origin")']
def emit(name, form, color, transform=''):
    rgb, metal, rough = palette[color]
    rgb = tuple(round(int(rgb[k:k+2],16)/255,4) for k in (0,2,4))
    glow = f',emissive={rgb},emissive_strength=2' if color in ('flame','light') else ''
    assert name not in parts
    parts[name] = parent
    code.append(f'{name} = {form}{transform} | mat("{color}",color={rgb},metallic={metal},roughness={rough}{glow})')

def place(x=0,y=0,z=0,rx=0,ry=0,rz=0):
    return f' | rot({rx},{ry},{rz}) | move({x},{y},{z})'
def shell(name, profile, color, t='', aspect=1, n=16):
    emit(name,f'revolve({profile},segs={n}) | scale(1,{aspect},1)',color,t)
def oval(name,size,color,t):
    emit(name,f'sphere(1,segs=12,rings=7) | scale{size}',color,t)
def slab(name,size,color,t,r=.01):
    emit(name,f'box{size} | bevel(all,{r})',color,t)
def panel(name,points,depth,color,t):
    emit(name,f'extrude2d({points},0,{depth}) | rot(90,0,0)',color,t)
def star(name,w,h,color,t):
    panel(name,[(0,h),(.22*w,.22*h),(w,0),(.22*w,-.22*h),(0,-h),(-.22*w,-.22*h),(-w,0),(-.22*w,.22*h)],.014,color,t)

parent='body'
shell('body',[(.238,.72),(.288,.91),(.358,1.135),(.351,1.23),(.21,1.37)],'ocean',aspect=.78)
shell('skirt',[(.366,.536),(.365,.57),(.272,.83)],'ocean',aspect=.78)
shell('hem',[(.364,.535),(.372,.54),(.369,.567)],'gold',aspect=.78)
for side,q in [('R',-1),('L',1)]:
    t=place(.14*q,-.214,.75,-18,0,25*q)
    panel('tailTrim'+side,[(-.119,0),(.119,0),(.151,-.239),(0,-.31),(-.147,-.239)],.018,'gold',t)
    panel('tail'+side,[(-.108,0),(.108,0),(.132,-.224),(0,-.289),(-.13,-.224)],.027,'azure',t)
    star('tailStar'+side,.035,.051,'gold',place(0,-.03,-.196)+t)
shell('belt',[(.299,.737),(.313,.746),(.31,.862),(.292,.875)],'leather',aspect=.84)
slab('buckle',(.187,.053,.144),'gold',place(.025,-.261,.805),.017)
slab('inlay',(.13,.031,.096),'sole',place(.025,-.286,.805))
slab('pin',(.085,.026,.019),'gold',place(.067,-.307,.805),.006)
t=place(-.245,-.192,.755,0,6,-33)
slab('pouch',(.2,.124,.204),'leather',t,.027)
slab('flap',(.208,.065,.11),'sole',place(0,-.048,.042)+t,.019)
slab('latch',(.054,.03,.064),'gold',place(0,-.089,.006)+t)
emit('sash','sheet([[(-.208,-.185,.84),(-.12,-.23,.794)],[(-.063,-.259,.98),(.03,-.27,.92)],[(.12,-.264,1.145),(.21,-.224,1.08)],[(.276,-.174,1.292),(.34,-.134,1.215)]],t=.024)','leather')
for i in range(3):
    shell('scarf'+str(i),[(.244,-.07),(.336,-.033),(.364,.024),(.33,.071),(.24,.086)],['wine','scarlet','scarlet'][i],place(0,0,1.286+.058*i,12-i*4,(-1)**i*8),.91)
oval('clasp',(.097,.039,.099),'gold',place(0,-.322,1.246))
oval('claspInset',(.079,.025,.078),'bronze',place(0,-.342,1.246))
star('compass',.069,.072,'gold',place(0,-.366,1.246))

parent='helmet'
shell('helmet',[(.24,1.398),(.302,1.49),(.318,1.751),(.246,1.87)],'night',aspect=1.03,n=24)
# Swept brows and a pointed bevor leave a recessed, V-shaped eye slit.
def visor(name,rings,color):
    rows=[]
    for z,w,d,drop in rings:
        rows.append([(round(w*sin(a),5),round(-d*cos(a),5),round(z-drop*max(0,cos(a))**7,5)) for a in (i*pi/12 for i in range(24))])
    emit(name,f'sheet({rows},t=.013,closed=true)',color)
visor('chin',[(1.431,.23,.273,.027),(1.47,.27,.307,.033),(1.607,.32,.37,.05)],'plate')
visor('chinGold',[(1.59,.325,.374,.049),(1.61,.325,.374,.049)],'gold')
visor('brow',[(1.695,.338,.386,.069),(1.725,.34,.384,.07)],'gold')
visor('dome',[(1.716,.332,.381,.066),(1.813,.321,.341,.029),(1.91,.264,.275,.008),(1.983,.155,.167,0),(2.012,.044,.05,0)],'plate')
ridge = [[(x,y,z) for x in [-.022,.022]] for y,z in [(0,2.024),(-.17,1.994),(-.28,1.913),(-.347,1.79),(-.39,1.662)]]
emit('ridge',f'sheet({ridge},t=.009)','gold')
for side,q in [('R',-1),('L',1)]:
    oval('eye'+side,(.022,.019,.016),'light',place(.096*q,-.31,1.61))
    for i in range(3):
        a=q*(.16+.207*i)
        slab('vent'+side+str(i),(.026,.02,.081-i*.006),'night',place(.292*sin(a),-.339*cos(a),1.486+i*.016,-22,0,a*57.3),.008)
    for j,(x,r,col) in enumerate([(.314,.103,'bronze'),(.341,.085,'gold'),(.356,.054,'steel')]):
        oval('pivot'+side+str(j),(.029,r,r),col,place(q*x,0,1.644))
shell('socket',[(.082,1.982),(.098,2.007),(.083,2.052),(.05,2.078)],'gold')
parent='crest'
for i in range(5):
    pts=[(0,0,2.04),(.06,-.15,2.35+i*.043),(-.25,.342,2.6-i*.032),(-.51+i*.063,.54,2.034+i*.063)]
    emit('crest' if i==0 else 'feather'+str(i),f'sweep([(.10*cos(i*pi/5),.085*sin(i*pi/5)) for i in range(10)],bezier({pts},segs=16),scale_end=.045)', 'scarlet' if i%2==0 else 'wine')
parent='cape'
rows=[]
for j in range(11):
    t=j/10
    row=[]
    for k in range(19):
        u=k/9-1
        row.append(tuple(round(v,5) for v in (u*(.27+.36*t)-.62*t,.174+.41*t+(.018+.026*t)*cos(u*10+t)-.045*u*u,1.368-.94*t+(.036*u*u+.018*sin(7*u)+.01*(k%2))*t**6)))
    rows.append(row)
emit('cape',f'sheet({rows},t=.008)','scarlet')

for side,q in [('R',-1),('L',1)]:
    parent='leg'+side
    t=place(.205*q,.105*q,0,0,0,11*q)
    shell(parent,[(.111,.189),(.122,.379),(.143,.64),(.105,.71)],'night',t)
    shell('boot'+side,[(.118,.072),(.126,.216),(.15,.334)],'leather',t)
    shell('cuff'+side,[(.15,.296),(.161,.313),(.151,.346)],'bronze',t)
    shell('shoe'+side,[(.141,.031),(.15,.081),(.14,.144),(.091,.198)],'leather',place(0,-.072)+t,1.55)
    shell('sole'+side,[(.14,0),(.15,.017),(.15,.054)],'sole',place(0,-.072)+t,1.56)
    oval('knee'+side,(.143,.117,.142),'steel',place(0,-.096,.39)+t)
    oval('guard'+side,(.132,.09,.118),'plate',place(0,-.145,.399)+t)
    star('guardStar'+side,.044,.061,'gold',place(0,-.229,.41)+t)
    parent='arm'+side
    t=place(.432*q,0,1.229,0,18*q)
    oval(parent,(.124,.145,.206),'night',place(q*.455,0,1.066))
    shell('under'+side,[(.195,-.148),(.242,-.11),(.223,-.022)],'steel',t,1.08)
    shell('pauldron'+side,[(.254,-.066),(.254,.004),(.224,.1),(.175,.159),(.092,.197),(.038,.204)],'plate',t,1.07)
    shell('rim'+side,[(.243,-.09),(.261,-.073),(.26,-.034),(.251,-.024)],'gold',t,1.07)
    star('crest'+side,.087,.089,'gold',place(0,-.245,.044,-22)+t)
    for ix in [-1,1]:
        oval('stud'+side+str(ix+1),(.017,.017,.017),'bronze',place(ix*.132,-.23,-.053)+t)
    t=place(.498*q,0,.964,-39,-q*6)
    shell('brace'+side,[(.099,-.28),(.121,-.199),(.146,-.058),(.126,.012)],'plate',t)
    shell('lip'+side,[(.141,-.086),(.153,-.065),(.151,-.035),(.135,-.021)],'gold',t)
    shell('wrist'+side,[(.114,-.285),(.119,-.238),(.115,-.219)],'gold',t)
    oval('hand'+side,(.119,.123,.13),'sole',place(0,0,-.336)+t)
    for j in range(3):
        slab('digit'+side+str(j),(.095,.164,.046),'steel',place(.068*q,-.031,-.295-.052*j)+t,.016)

parent='armR'
t=place(-.534,-.211,.703,109,0,-55)
shell('grip',[(.046,-.204),(.042,.194)],'sole',t)
shell('pommel',[(.036,-.247),(.074,-.206),(.056,-.165)],'gold',t,n=8)
panel('cross',[(-.244,-.062),(-.21,.041),(-.083,.029),(0,.073),(.083,.029),(.21,.041),(.244,-.062),(.192,-.029),(.079,-.021),(0,-.08),(-.079,-.021),(-.192,-.029)],.073,'gold',place(0,.036,.186)+t)
oval('hilt',(.086,.058,.092),'bronze',place(0,0,.19)+t)
star('hiltStar',.071,.086,'gold',place(0,0,0,180)+place(0,.06,.19)+t)
def diamond(w,d):
    return [(-w,0),(0,-d),(w,0),(0,d)]
emit('blade',f'loft({[(.213,diamond(.089,.033)),(.298,diamond(.107,.033)),(.944,diamond(.071,.024)),(1.124,diamond(.002,.002))]},segs=8)','edge',t)
panel('fuller',[(-.018,.286),(0,.319),(.018,.286),(0,.836)],.006,'steel',place(0,.034,0,-.65)+t)
parent='armL'
t=place(.621,-.319,.942,-12,0,19)
outline=[(0,-.607),(.252,-.342),(.373,-.065),(.386,.374),(0,.566),(-.386,.374),(-.373,-.065),(-.252,-.342)]
for name,k,d,col in [('shield',1,.071,'bronze'),('border',.992,.091,'gold'),('field',.917,.106,'ocean'),('wire',.855,.11,'bronze'),('inner',.836,.114,'ocean')]:
    panel(name,[(x*k,z*k) for x,z in outline],d,col,t)
star('sun',.308,.454,'gold',place(0,-.116,0)+t)
star('rays',.233,.233,'bronze',place(0,-.114,0,0,45)+t)
for i,(x,z) in enumerate(outline):
    oval('rivet'+str(i),(.014,.014,.014),'bronze',place(x*.955,-.094,z*.955)+t)
lamp=place(0,-.209,0)+t
shell('glass',[(.086,-.144),(.109,.113)],'flame',lamp,n=8)
shell('base',[(.036,-.212),(.108,-.169),(.108,-.135)],'gold',lamp,n=8)
shell('roof',[(.143,.11),(.144,.129),(.041,.204),(.029,.232)],'gold',lamp,n=8)
for i in range(4):
    a=45+90*i
    slab('lanternPost'+str(i),(.032,.032,.273),'bronze',place(0,-.108,-.009,5)+place(rz=a)+lamp,.005)
star('spark',.049,.087,'light',place(0,-.101,-.011,-5)+lamp)

def build(path):
    subprocess.run(['sculta','eval','--scene','--strict','--out',str(path)],input='\n'.join(code),text=True,check=True)




# Each plate follows its nearest moving link.
def animate(folder):
    hinges = {
        'helmet': ('body',(0,0,1.39),(0,0,1),-6,6),
        'crest': ('helmet',(0,0,2.01),(1,0,0),-4,6),
        'cape': ('body',(0,.18,1.34),(1,0,0),-2,9),
        'armR': ('body',(-.43,0,1.225),(1,0,0),-4,2),
        'armL': ('body',(.43,0,1.225),(1,0,0),0,-4),
    }
    # Solve one proxy per moving group. Keep the original Sculta materials and geometry.
    lines=['rig = assembly() | part_box("body",size=(0.5,0.4,0.5),at=(0,0,1))']
    for name,(_,anchor,_,_,_) in hinges.items():
        lines.append(f'  | part_box("{name}",size=(0.12,0.12,0.12),at={anchor})')
    lines.append('  | rig_from_parts(root="body",name="LanternKnight")')
    for name,(root,anchor,axis,_,_) in hinges.items():
        lines.append(f'  | joint("j_{name}",parent="{root}",child="{name}",type="hinge",axis={axis},anchor={anchor},range=(-25,25))')
    lines.append('idle = rig | animate(name="Idle-loop",duration=2.4,fps=20,loop=true)')
    for name,(_,_,_,a,b) in hinges.items():
        lines.append(f'  | actuate("j_{name}",from={a},to={b},ease="smoothstep",cyclic=true)')
    lines.append('  | lint(swept_collision=false)')
    path=folder/'motion.glb'
    subprocess.run(['bonedry','eval','--strict','--deny-warnings','--out',str(path),'-e','\n'.join(lines)],check=True)
    return read_glb(path)

def read_glb(path):
    blob=path.read_bytes()
    size=struct.unpack_from('<I',blob,12)[0]
    return json.loads(blob[20:20+size]),blob[28+size:]

def values(source,index):
    doc,data=source
    acc=doc['accessors'][index]
    view=doc['bufferViews'][acc['bufferView']]
    start=view.get('byteOffset',0)+acc.get('byteOffset',0)
    fmt={5126:'f',5123:'H',5125:'I'}[acc['componentType']]
    width={'SCALAR':1,'VEC3':3,'VEC4':4}[acc['type']]
    item=struct.Struct('<'+fmt*width)
    return [item.unpack_from(data,start+i*view.get('byteStride',item.size)) for i in range(acc['count'])]

def rotate(q,v):
    x,y,z,w=q
    a,b,c=v
    i,j,k=2*(y*c-z*b),2*(z*a-x*c),2*(x*b-y*a)
    return (a+w*i+y*k-z*j,b+w*j+z*i-x*k,c+w*k+x*j-y*i)

def package(model,motion,output):
    # Bake Sculta instances into a single mesh, batching by material.
    # Rigid skinning keeps hard armor edges intact and avoids 124 draw calls.
    doc=model[0]
    rig=motion[0]
    nodes=rig['nodes']
    ids={node['name']:i-1 for i,node in enumerate(nodes) if i}
    for node in nodes[1:]:
        node.pop('mesh')
    groups={}
    for node in doc['nodes']:
        group=parts[node['name']]
        joint=ids.get(group,ids['body'])
        scale=node.get('scale',[1]*3)
        rot=node.get('rotation',[0,0,0,1])
        trans=node.get('translation',[0]*3)
        for prim in doc['meshes'][node['mesh']]['primitives']:
            vertices,normals,joints,indices=groups.setdefault(prim['material'],([],[],[],[]))
            offset=len(vertices)
            for v in values(model,prim['attributes']['POSITION']):
                xyz=rotate(rot,[a*b for a,b in zip(v,scale)])
                vertices.append(tuple(a+b for a,b in zip(xyz,trans)))
                joints.append((joint,0,0,0))
            for v in values(model,prim['attributes']['NORMAL']):
                normal=rotate(rot,[a/b for a,b in zip(v,scale)])
                length=sum(a*a for a in normal)**.5
                normals.append(tuple(a/length for a in normal))
            indices.extend((offset+i,) for i, in values(model,prim['indices']))
    data=bytearray()
    accessors=[]
    views=[]
    def add(rows,kind='f',bounds=False):
        data.extend(bytes(-len(data)%4))
        width=len(rows[0])
        fmt=struct.Struct('<'+kind*width)
        view=dict(buffer=0,byteOffset=len(data),byteLength=fmt.size*len(rows))
        for row in rows:
            data.extend(fmt.pack(*row))
        acc=dict(bufferView=len(views),count=len(rows),componentType={'B':5121,'H':5123,'f':5126}[kind],
                 type={1:'SCALAR',3:'VEC3',4:'VEC4',16:'MAT4'}[width])
        if bounds:
            acc.update(min=list(map(min,zip(*rows))),max=list(map(max,zip(*rows))))
        views.append(view)
        accessors.append(acc)
        return len(accessors)-1
    primitives=[]
    for material,(v,n,j,idx) in groups.items():
        assert len(v)==len(n)==len(j) and max(idx)[0]<len(v)
        attrs=dict(POSITION=add(v,bounds=True),NORMAL=add(n),JOINTS_0=add(j,'B'),WEIGHTS_0=add([(1,0,0,0)]*len(v)))
        primitives.append(dict(attributes=attrs,indices=add(idx,'H'),material=material))
    inverses=[]
    for node in nodes[1:]:
        x,y,z=node['translation']
        assert node['rotation']==[0,0,0,1] and node['scale']==[1,1,1]
        inverses.append((1,0,0,0, 0,1,0,0, 0,0,1,0, -x,-y,-z,1))
    skin=dict(joints=list(range(1,len(nodes))),inverseBindMatrices=add(inverses),skeleton=0)
    nodes[0]['children'].append(len(nodes))
    nodes.append(dict(name='Armor',mesh=0,skin=0))
    clip=rig['animations'][0]
    time=add(values(motion,clip['samplers'][0]['input']),bounds=True)
    for sampler in clip['samplers']:
        keys=values(motion,sampler['output'])
        assert max(abs(a-b) for a,b in zip(keys[0],keys[-1]))<.0001
        sampler.update(input=time,output=add(keys))
    data.extend(bytes(-len(data)%4))
    final=dict(asset=dict(version='2.0',generator='Sculta + BoneDry'),scene=0,scenes=[dict(nodes=[0])],
               materials=doc['materials'],extensionsUsed=doc['extensionsUsed'],meshes=[dict(primitives=primitives)],
               nodes=nodes,skins=[skin],animations=[clip],buffers=[dict(byteLength=len(data))],
               bufferViews=views,accessors=accessors)
    meta=json.dumps(final,separators=(',',':')).encode()
    meta+=b' '*(-len(meta)%4)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(struct.pack('<4sIII4s',b'glTF',2,28+len(meta)+len(data),len(meta),b'JSON')+
                       meta+struct.pack('<I4s',len(data),b'BIN\0')+data)

if __name__ == '__main__':
    source = Path(__file__).resolve().parent
    default = source.parents[2] / 'gltf' / 'lantern_knight.glb'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--glb-only', type=Path, metavar='PATH',
                        help='Write the model to PATH without updating the tracked preview')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'parts.glb'
        build(path)
        package(read_glb(path), animate(Path(tmp)), args.glb_only or default)
    if not args.glb_only:
        subprocess.run(['jolteon','eval','studio.jolt','--strict','--out','preview.png'],
                       cwd=source, check=True)
