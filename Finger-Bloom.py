# -*- coding: utf-8 -*-
"""Sakura3D 的指尖开花镜头。直接复用已有的对象、网格、花朵层级和材质。
在未做绑定的 Sakura3D.blend 中执行。只写新工程，底片 Finger-Plate.mov 与新工程并排放置。
"""
import bpy as b, numpy as np, json, os, math
from mathutils import Vector as V,Matrix as M
from pathlib import Path
D=b.data
source=b.context.scene
outdir=Path(D.filepath).parent
assert 'Finger_Trigger' not in D.objects and '樱 · 110' in D.objects and '花枝 · 整体' in D.objects, '请选择尚未绑定的花枝原工程'
assert source.name=='01 · 花枝 3D' and not D.is_dirty, '请先保留当前未保存的更改再使用原工程运行。'
destination=outdir/'Finger-Bloom.blend'
if destination.exists():raise FileExistsError('目标副本已经存在，为保护工程已终止。')
if not b.app.background:
 for area in b.context.screen.areas:
  if area.type=='VIEW_3D':area.spaces.active.shading.type='SOLID'
plate=outdir/'Finger-Plate.mov'
assert plate.is_file(),str(plate)
cal=json.loads('''{"camera":[[0.9998469088470533,0.0161811678136346,0.0066579784604190876,1.8938464835990385],[-0.002668605360667985,0.5170810626127454,-0.8559322714051054,-20.883816815682977],[-0.01729269829787772,0.8557834682298209,0.5170450832278725,11.084996405144059],[0,0,0,1]],"f":253,"width":13.16,"aspect":1.39,"track":[[103,0.96028,0.37518],[104,1.05101,0.32488],[104,1.05101,0.32488],[105,1.12873,0.27891],[105,1.12873,0.27891],[106,1.21122,0.23496],[107,1.27946,0.2247],[107,1.27946,0.2247],[108,1.36904,0.15325],[109,1.57661,0.14806],[109,1.57661,0.14806],[110,1.61775,0.15752],[110,1.61775,0.15752],[111,1.71067,0.15896],[112,1.81154,0.16247],[112,1.81154,0.16247],[113,1.88872,0.18481],[114,2.03352,0.26317],[114,2.03352,0.26317],[115,1.86984,0.318],[115,1.86984,0.318],[116,1.87986,0.34125],[117,1.90526,0.40262],[117,1.90526,0.40262],[118,1.85904,0.36996],[119,2.03351,0.33205],[119,2.03351,0.33205],[120,1.93436,0.31589],[120,1.93436,0.31589],[122,1.62758,0.22092],[123,1.49046,0.23074],[124,1.16061,0.24221],[125,1.05827,0.24508],[126,0.98241,0.28936],[127,0.90935,0.32358],[127,0.90935,0.32358],[128,1.04458,0.32583],[129,0.91452,0.30989],[129,0.91452,0.30989],[130,0.83649,0.26629],[130,0.83649,0.26629],[131,0.76123,0.22436],[131,0.76123,0.22436],[131,0.76123,0.22436],[132,0.70928,0.14826],[132,0.70928,0.14826],[133,0.6583,0.0829],[133,0.6583,0.0829],[133,0.6583,0.0829],[134,0.61184,0.11565],[134,0.61184,0.11565],[134,0.61184,0.11565],[135,0.48981,0.124],[135,0.48981,0.124],[135,0.48981,0.124],[135,0.48981,0.124],[136,0.39049,0.12243],[136,0.39049,0.12243],[136,0.39049,0.12243],[137,0.27914,0.09776],[137,0.27914,0.09776],[137,0.27914,0.09776],[137,0.27914,0.09776],[138,0.26743,0.08352],[138,0.26743,0.08352],[138,0.26743,0.08352],[139,0.197,0.06521],[139,0.197,0.06521],[139,0.197,0.06521],[139,0.197,0.06521],[140,0.07745,0.00424],[140,0.07745,0.00424],[140,0.07745,0.00424],[140,0.07745,0.00424],[141,0.01652,-0.00657],[141,0.01652,-0.00657],[141,0.01652,-0.00657],[142,-0.00069,-0.00524],[142,-0.00069,-0.00524],[142,-0.00069,-0.00524],[142,-0.00069,-0.00524],[143,-0.05092,-0.03874],[143,-0.05092,-0.03874],[143,-0.05092,-0.03874],[144,-0.04509,-0.04455],[144,-0.04509,-0.04455],[144,-0.04509,-0.04455],[145,-0.0347,-0.04864],[145,-0.0347,-0.04864],[145,-0.0347,-0.04864],[146,-0.05821,-0.07459],[146,-0.05821,-0.07459],[147,-0.00234,-0.00523],[147,-0.00234,-0.00523],[148,0.00965,0.00325],[148,0.00965,0.00325],[149,0.02292,0.01439],[149,0.02292,0.01439],[150,0.01385,0.09793],[150,0.01385,0.09793],[151,-0.00777,0.13606],[151,-0.00777,0.13606],[152,-0.02731,0.16304],[152,-0.02731,0.16304],[153,-0.0559,0.15403],[154,-0.08305,0.14378],[155,-0.14447,0.14538],[155,-0.14447,0.14538],[156,-0.20173,0.14566],[157,-0.2495,0.10616],[158,-0.31654,0.06841],[159,-0.35115,0.10514],[159,-0.35115,0.10514],[160,-0.36921,0.09576],[161,-0.41228,0.11538],[162,-0.45888,0.13377],[163,-0.68404,0.16734],[164,-0.68588,0.18303],[165,-0.68803,0.20061],[166,-0.68657,0.21856],[168,-0.80585,0.3181],[169,-0.91378,0.31993],[171,-1.11655,0.33298],[172,-1.18855,0.35258],[174,-1.5033,0.358],[177,-1.73142,0.42618],[179,-1.84947,0.57575],[183,-2.03605,0.58228],[187,-1.98453,0.77327],[191,-2.33766,0.84557],[196,-2.78302,0.76635],[196,-2.78302,0.76635],[197,-2.87225,0.71695],[198,-2.85857,0.67283],[199,-2.82457,0.63283],[200,-2.74804,0.65965],[200,-2.74804,0.65965],[201,-2.85952,0.68494],[202,-2.85929,0.67624],[202,-2.85929,0.67624],[203,-2.84894,0.78585],[204,-2.92556,0.75302],[205,-2.98983,0.71227],[206,-3.24296,0.51911],[206,-3.24296,0.51911],[207,-3.19722,0.48747],[208,-3.15984,0.51512],[208,-3.15984,0.51512],[209,-3.06986,0.61553],[210,-3.15925,0.61854],[211,-3.09374,0.67026],[212,-3.11104,0.69427],[212,-3.11104,0.69427],[213,-3.2008,0.69622],[214,-3.38575,0.66393],[214,-3.38575,0.66393],[215,-3.44037,0.68393],[216,-3.55933,0.54149],[217,-3.59004,0.66562],[218,-2.99768,1.22989]]}''')
root=D.objects['花枝 · 整体']
flowers=sorted(list(D.collections['花序 · 110 朵'].objects),key=lambda o:o.name)
leaves=D.collections['03 叶片与花苞']
assert len(flowers)==110
def curves(obj):
 for layer in obj.animation_data.action.layers:
  for strip in layer.strips:
   for bag in strip.channelbags:yield from bag.fcurves
def ease(obj,kind='LINEAR'):
 for fc in curves(obj):
  for k in fc.keyframe_points:
   k.interpolation=kind
   if kind=='BEZIER':k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
def addobj(name,data=None):
 o=D.objects.new(name,data);rig.objects.link(o);return o
sc=D.scenes.new('03 · 指尖引导开花')
for col in source.collection.children:
 if col.name[:2] in {'01','02','03','04','05'} or col.name.startswith('花序'):sc.collection.children.link(col)
sc.collection.objects.link(root)
rig=D.collections.new('09 · 实拍合成与触发器')
sc.collection.children.link(rig)
sc.frame_start=1;sc.frame_end=160
r=sc.render;r.engine='CYCLES'
r.resolution_x=480;r.resolution_y=272;r.resolution_percentage=100
r.fps=30;r.fps_base=1.001
r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB'
r.film_transparent=False;r.filepath='//Preview-'
r.use_motion_blur=False
sc.view_settings.view_transform='Standard'
sc.cycles.samples=20;sc.cycles.use_denoising=False;sc.cycles.pixel_filter_type="GAUSSIAN";r.filter_size=1.25;r.dither_intensity=0;sc.cycles.max_bounces=5
sc.cycles.preview_samples=6;sc.cycles.use_preview_denoising=True
sc.cycles.transparent_max_bounces=8
sc['原视频帧率']='30000 / 1001'
sc['镜头说明']='选取原视频向右划动的一段，按指尖位置对齐时间，直接使用源帧。相机偏移每帧跟踪屏幕。'
sc['预览']='第 30 帧枯木，第 80 帧生长中，第 130 帧绽放。保留 RGB 实景背景。'
sc['校准']='通过屏幕四角估算透视。相机和接收面一起放入模型坐标，保留原有四处着地点。'
for f,desc in [(30,'起点 · 枯木'),(80,'指尖 · 半开'),(130,'终点 · 盛开')]:sc.timeline_markers.new(desc,frame=f)
# 既有树枝的接触平面 z = 0.019x + 0.131y - 2.82
normal=V((-.019,-.131,1)).normalized()
xx=V((1,0,.019)).normalized();yy=normal.cross(xx)
orient=M([xx,yy,normal]).transposed().to_4x4()
screen_to_branch=M.Translation((0,0,-2.82))@orient@M.Translation((0,-1.32,0))
camd=D.cameras.new('实拍 · 屏幕四角解算')
cam=addobj('iPad · 实拍相机',camd);sc.camera=cam
cam.matrix_world=screen_to_branch@M(cal['camera'])
camd.sensor_fit='HORIZONTAL';camd.sensor_width=36;camd.lens=cal['f']*36/480
camd.clip_start=.05;camd.clip_end=120
for j,(_,dx,dy) in enumerate(cal['track'],1):
 camd.shift_x=-dx/480;camd.shift_y=dy/480
 for key in ('shift_x','shift_y'):camd.keyframe_insert(key,frame=j)
ease(camd)
def movieuser(ui):
 ui.frame_start=1;ui.frame_offset=0;ui.frame_duration=160;ui.use_auto_refresh=True;ui.use_cyclic=False
movie=D.images.load(str(plate));movie.filepath='//Finger-Plate.mov';movie.name='实拍底片 · 左至右 160f';movie.source='MOVIE'
camd.show_background_images=True
bg=camd.background_images.new();bg.source='IMAGE';bg.image=movie;bg.alpha=1.0;bg.display_depth='BACK';bg.frame_method='FIT';movieuser(bg.image_user)
def node(t,k,x,y):
 a=t.nodes.new('ShaderNode'+k);a.location=(x,y);return a
def env(sc):
 wr=D.worlds.new('室内 · 暖桌反射与自然环境光');wr.use_nodes=True;sc.world=wr
 t=wr.node_tree;t.nodes.clear();L=t.links.new
 final=node(t,'OutputWorld',870,15);mux=node(t,'MixShader',631,15)
 lp=node(t,'LightPath',-215,420)
 platebg=node(t,'Background',342,-135)
 uv=node(t,'TexCoord',-620,-221)
 tex=node(t,'TexImage',-232,-164);tex.image=movie;tex.extension='EXTEND';tex.interpolation='Closest';movieuser(tex.image_user)
 L(uv.outputs['Window'],tex.inputs['Vector']);L(tex.outputs[0],platebg.inputs[0])
 fill=node(t,'Background',341,53);fill.inputs[0].default_value=(.45,.40,.355,1);fill.inputs[1].default_value=.42
 h=node(t,'MixRGB',-52,105);h.inputs[1].default_value=(.45,.40,.355,1);h.inputs[2].default_value=(.058,.033,.048,1)
 L(lp.outputs['Is Glossy Ray'],h.inputs[0]);L(h.outputs[0],fill.inputs[0])
 L(lp.outputs['Is Camera Ray'],mux.inputs[0]);L(fill.outputs[0],mux.inputs[1]);L(platebg.outputs[0],mux.inputs[2]);L(mux.outputs[0],final.inputs[0])
env(sc)
def panel(name,where,target,power,size,rgb):
 data=D.lights.new(name,'AREA');data.energy=power;data.shape='DISK';data.size=size;data.color=rgb
 ob=addobj(name,data);ob.visible_glossy=False;ob.location=screen_to_branch@V(where)
 ob.rotation_euler=(screen_to_branch@V(target)-ob.location).to_track_quat('-Z','Y').to_euler()
 return ob
panel('窗光 · 右上方',(6.8,-3.5,11),(.1,1,1.3),1520,5.1,(1,.936,.84))
panel('桌面 · 暖反射',(-6,-5,4),(0,1,2),235,6.5,(1,.66,.43))
panel('上沿 · 柔和轮廓',(-.5,5.8,6.6),(0,1,2.3),574,4.0,(.92,.91,1))
panel('玻璃 · 冷补光',(3.7,-3.1,1.3),(0,1,2),62,3.8,(.61,.76,1))
def surface(name,z,material):
 w=cal['width']*.487;h=cal['width']/cal['aspect']*.473
 me=D.meshes.new(name);me.from_pydata([(-w,-h*.46,z),(w,-h*.46,z),(w,h,z),(-w,h,z)],[],[(0,1,2,3)])
 o=addobj(name,me);o.matrix_world=screen_to_branch;o.data.materials.append(material);o.display_type='WIRE'
 return o
mat=D.materials.new('玻璃 · 接触阴影');mat.use_nodes=True
t=mat.node_tree
p=next(q for q in t.nodes if q.type=='BSDF_PRINCIPLED')
p.inputs[0].default_value=(.32,.30,.32,1);p.inputs['Roughness'].default_value=.73;p.inputs['Specular IOR Level'].default_value=.08
catch=surface('iPad · Shadow Catcher',0,mat);catch.is_shadow_catcher=True
catch['用途']='仅接收花枝和细梗的接触阴影'
def reflection():
 mat=D.materials.new('iPad · 玻璃淡紫倒影');mat.use_nodes=True;t=mat.node_tree;t.nodes.clear();L=t.links.new
 out=node(t,'OutputMaterial',680,0);m=node(t,'MixShader',400,0)
 clear=node(t,'BsdfTransparent',127,35)
 spec=node(t,'BsdfAnisotropic',127,-165);spec.inputs['Color'].default_value=(.92,.78,1,1);spec.inputs['Roughness'].default_value=.055
 m.inputs[0].default_value=.115
 L(clear.outputs[0],m.inputs[1]);L(spec.outputs[0],m.inputs[2]);L(m.outputs[0],out.inputs[0])
 ob=surface('iPad · 半透玻璃反射',.003,mat);ob.visible_shadow=False;ob.visible_diffuse=False;ob.visible_glossy=False
 return ob
glass=reflection()

trigger=addobj('Finger_Trigger');trigger.empty_display_type='SPHERE';trigger.empty_display_size=.23;trigger.show_in_front=True
trigger['用途']='按弧长匀速运动，花序和嫩叶按其 X 过线时刻触发'
# Sample the upper contour as a continuous curve at equal intervals of true arc length.
xs=np.linspace(-6.1,7.15,1801)
z=-.34+1.22*np.exp(-((xs+.35)/3.04)**2)+.27*np.sin(.91*xs+2.42)+.67/(1+np.exp(-3*(xs-3.95)))
ys=-.57+.15*np.cos(xs*.81)
path=np.stack((xs,ys,z),axis=1)
dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
time=30+100*dist/dist[-1]
for j in range(30,131):
 trigger.location=[float(np.interp(j,time,coord)) for coord in path.T]
 trigger.keyframe_insert('location',frame=j,group='指尖弧线')
ease(trigger)
def bloom(o,at,rise,settle):
 base=o.scale.copy();o['触发帧']=round(at,3)
 assert not o.animation_data
 for j,scalefactor in [(at,0),(at+rise,1.1),(at+rise+settle,1.)]:
  o.scale=base*scalefactor;o.keyframe_insert(data_path='scale',frame=float(j),group='指尖 · 弹性开花')
 ease(o,'BEZIER')
def pulse(o,order,kind):
 x=o.matrix_world.translation.x
 crossing=float(np.interp(x,xs,time))
 dt=math.sin(order*14.712)*.61+.66
 start=max(30.,crossing+dt*(.42 if kind=='leaf' else .85))
 dur=4.8+.85*math.sin(order*1.89) if kind=='flower' else 3.95+.65*math.cos(order*1.57)
 tail=3.16+.45*math.cos(order*5.41)
 fac=min(1.,(129.98-start)/(dur+tail))
 assert fac>.12,(o.name,start)
 return (start,dur*fac,tail*fac)
for i,o in enumerate(flowers):bloom(o,*pulse(o,i,'flower'))
buds=[o for o in leaves.objects if o.name.startswith('蕾') and o.parent==root]
green=[o for o in leaves.objects if o.name.startswith('叶') and o.parent==root]
hulls=[o for o in leaves.objects if o.name.startswith('萼') and o.parent==root]
for i,o in enumerate(green):bloom(o,*pulse(o,i,'leaf'))
for i,o in enumerate(buds):
 when=pulse(o,i,'bud');bloom(o,*when)
 cap=min(hulls,key=lambda k:(k.location-o.location).length)
 hulls.remove(cap);bloom(cap,*when)
assert not hulls
print('Bound',len(flowers),len(green),len(buds),flush=True)
def board(f):
 sc.frame_set(f);b.context.view_layer.update()
 scales=np.array([o.scale.x for o in flowers])
 print('Check frame',f, 'open',sum(scales>.001),'settled',sum(scales==1),'minMax',scales.min(),scales.max(), 'trigger',tuple(round(u,3) for u in trigger.location),flush=True)
if b.context.window:b.context.window.scene=sc
for f in [30,80,130]:board(f)
sc.frame_set(80)

# 合成只替换树枝与玻璃覆盖范围。用原帧直接输出其余 RGB 像素。
vl=sc.view_layers[0];vl.use_pass_z=True;vl.use_pass_object_index=True;glass.pass_index=7;catch.pass_index=7;vl.pass_alpha_threshold=.0
sc.cycles.use_denoising=True
t=D.node_groups.new('实景合成 · 保留原帧','CompositorNodeTree')
sc.compositing_node_group=t
t.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
L=t.links.new
def cn(kind,x,y):
 a=t.nodes.new(kind);a.location=(x,y);return a
def combine(a,c,fac,x,y):
 n=cn('ShaderNodeMix',x,y);n.data_type='RGBA'
 L(a,n.inputs[6]);L(c,n.inputs[7]);L(fac,n.inputs[0]);return n.outputs[2]
def soft(a,w,x,y):
 n=cn('CompositorNodeBlur',x,y)
 n.inputs[1].default_value=(w,w)
 L(a,n.inputs[0]);return n.outputs[0]
rr=cn('CompositorNodeRLayers',-1190,400);rr.scene=sc
orig=cn('CompositorNodeImage',-752,-307);orig.image=movie;movieuser(orig)
fn=cn('ShaderNodeMath',-924,480);fn.operation='LESS_THAN';fn.inputs[1].default_value=68.
L(rr.outputs['Depth'],fn.inputs[0])
ex=cn('CompositorNodeDilateErode',-753,733);ex.inputs[1].default_value=1;L(fn.outputs[0],ex.inputs[0])
sm=soft(ex.outputs[0],1.45,-685,474)
k=cn('ShaderNodeMath',-495,454);k.operation='MULTIPLY';k.inputs[1].default_value=1.32;k.use_clamp=True;L(sm,k.inputs[0])

def mathnode(op,a,c,x,y):
 h=cn('ShaderNodeMath',x,y);h.operation=op
 for z,v in enumerate([a,c]):
  if hasattr(v,'node'):L(v,h.inputs[z])
  else:h.inputs[z].default_value=v
 return h.outputs[0]
def colorop(a,c,op,x,y):
 m=cn('ShaderNodeMix',x,y);m.data_type='RGBA';m.blend_type=op;m.inputs[0].default_value=1.0
 L(a,m.inputs[6]);L(c,m.inputs[7]);return m.outputs[2]
idn=cn('CompositorNodeIDMask',-920,248);idn.inputs[1].default_value=7;idn.inputs[2].default_value=True;L(rr.outputs['Object Index'],idn.inputs[0])
surf=idn.outputs[0];albedo=orig.outputs[0]
# 只处理玻璃亮度变化量，画面与原视频纹理直接透过。靠近手指的一侧减弱反射。
delta=colorop(rr.outputs['Image'],albedo,'SUBTRACT',-450,-368)
dull=soft(delta,2.25,-261,-399)
clean=colorop(albedo,dull,'ADD',-44,-418)
feather=soft(fn.outputs[0],14,-347,30)
edge=mathnode('SUBTRACT',feather,.492,-105,11)
falloff=mathnode('MULTIPLY',edge,2.05,134,9);falloff.node.use_clamp=True
less=mathnode('MULTIPLY',falloff,.69,370,10)
fx=combine(albedo,clean,less,587,-138)
gl=combine(rr.outputs['Image'],fx,surf,815,151)
comp=combine(albedo,gl,k.outputs[0],1068,349)
out=cn('NodeGroupOutput',1308,389);L(comp,out.inputs[0])

# 只有副本保存开花动画，源文件始终保持原样。
if not b.app.background:
 for a in b.context.screen.areas:
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.camera=cam;v.region_3d.view_perspective='CAMERA'
   v.region_3d.view_camera_zoom=11.;v.region_3d.view_camera_offset=(0,0)
   v.overlay.show_overlays=False;v.shading.use_scene_world_render=True
   v.shading.type='RENDERED'
sc.frame_set(80)
sc.render.film_transparent=False
sc.render.image_settings.color_mode='RGB'
movie.filepath='//Finger-Plate.mov'
sc.render.filepath='//Preview-'
txt=D.texts.new('镜头说明.txt')
txt.write('''03 · 指尖引导开花
当前工程为动画副本。现有花枝与材质保持原网格，开花关键帧在「花序 · 110 朵」及嫩叶、花蕾上。
Finger_Trigger 沿枝条上方弧线匀速划过，物体自定义属性「触发帧」记录各自时刻。
F12 渲染显示最终合成。第 30 / 80 / 130 帧分别为枯木、半开、全开。
实拍底片 Finger-Plate.mov 应与本文件放在同一个文件夹中。源视频从左向右的片段按手势映射到 160 帧时间线，保留源帧原分辨率，无重绘或混帧。底片只含画面。
合成器保留背景，单独调节阴影接收面和玻璃反光。当前仅设置 RGB 预览，Film Transparent 保持关闭。''')
if (outdir/'Finger-Bloom.py').exists():
 code=D.texts.new('Finger-Bloom.py');code.write((outdir/'Finger-Bloom.py').read_text(encoding='utf-8-sig'))
b.ops.wm.save_as_mainfile(filepath=str(destination),relative_remap=True)
print('Saved',D.filepath,sc.name,len(sc.objects),sc.frame_current,flush=True)

