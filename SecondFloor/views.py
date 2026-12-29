# Cameras and practical lights
for i,(x0,y0,en) in enumerate([(2.83,4.133,122),(4.4,7.257,104),(4.488,10.638,119),(1.804,12.385,84),(-2.23,7.146,101),(-2.117,10.408,108),(8.191,11.78,99),(8.222,4.687,106),(8.31,7.696,67),(8.31,9.122,66)]):
    h0=2.694 if x0>6.2 else 2.97
    k=item(EQUIP,'Lamp_%02d'%i)
    rod(k,nickel,(x0,y0,h0-.058),(x0,y0,h0),.221,n=48)
    rod(k,glow,(x0,y0,h0-.079),(x0,y0,h0-.057),.214,n=48)
    area((x0,y0,Z+h0-.135),en,1.974,None,(1,.916,.802))
finish()
for pt,tgt,en,w in [
    ((3.09,.003,4.977),(3.124,5.025,3.539),467,3.515),
    ((-1.772,5.55,4.778),(-2.393,9.041,3.635),167,2.18),
    ((-2.654,11.935,4.69),(-2.207,8.955,3.85),167,2.265),
    ((4.421,13.25,4.761),(4.126,8.854,3.742),164,2.119),
    ((8.271,13.248,4.784),(8.658,10.796,3.747),133,2.073),
    ((8.307,3.035,4.694),(8.319,5.477,3.681),145,2.095)]:
    area(pt,en,w,tgt,(.768,.852,1.0),1.52)
area((1.646,9.115,7.186),77,1.365)
area((.648,8.969,4.129),55,.883)
bg.inputs[1].default_value=1.811
sun.energy=4.382
so.rotation_euler=V((-2.572,4.35,-3.422)).to_track_quat('-Z','Y').to_euler()
views={
'Family':((-.383,9.713,4.65),(-3.25,8.632,4.335),17.66),
'Beds':((-.433,6.033,4.742),(-2.763,8.811,4.38),18.65),
'Gallery':((1.218,6.87,4.711),(3.521,2.638,4.487),21.8),
'Landing':((5.458,3.187,4.67),(2.326,8.001,4.619),19.75),
'Stair':((3.859,6.026,4.69),(1.663,9.124,4.644),17.9),
'RoomC':((6.65,10.302,4.69),(9.302,12.03,4.323),19.35),
'RoomD':((6.731,6.48,4.71),(9.086,4.352,4.287),19.18),
'Bath':((.352,11.773,4.681),(2.272,12.399,4.364),16.32),
'Atrium':((4.949,3.297,4.761),(2.713,.549,2.878),17),
'Library':((5.366,5.145,4.586),(1.204,3.72,4.582),21.77),
'Exterior':((-11.53,-16.005,3.748),(1.333,2.052,3.66),34)}
cams={n:camera(n,*a) for n,a in views.items()}
for cam in cams.values():
    cols[LIGHTS].objects.link(cam);cols[N].objects.unlink(cam)
s.camera=cams['Gallery']
s.render.resolution_x=1920;s.render.resolution_y=1320;s.render.resolution_percentage=100
s.cycles.max_bounces=9;s.cycles.diffuse_bounces=6;s.cycles.samples=56;s.cycles.adaptive_threshold=.031
s.view_settings.exposure=-1.124;s.render.filepath='//Gallery.png'
s['二楼标高']=Z;s['说明']='正面朝 -Y，卧室 E 在西，C、D 在东。49 为门扇，47 为外开窗，局部 Z 轴旋转 OpenDeg 度。'
b.context.view_layer.update()
for scr in b.data.screens:
    for eng in scr.areas:
        if eng.type=='VIEW_3D':
            sp=eng.spaces.active;sp.shading.color_type='MATERIAL';sp.overlay.show_overlays=False;sp.shading.show_cavity=True
            sp.clip_start=.02;sp.region_3d.view_distance=4.8;sp.region_3d.view_location=(2.998,4.02,4.48);sp.region_3d.view_rotation=s.camera.rotation_euler.to_quaternion();sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=9
b.ops.object.select_all(action='DESELECT')
# A linked cutaway scene with its own wall caps, door swing and stairs.
def plan_scene():
    sc=b.data.scenes.new('二楼平面 | 正面朝下')
    sc.unit_settings.system='METRIC';sc.render.engine='CYCLES';sc.cycles.device=s.cycles.device;sc.cycles.use_denoising=True;sc.cycles.samples=42
    sc.render.resolution_x=2160;sc.render.resolution_y=1900;sc.render.resolution_percentage=100;sc.render.filepath='//Plan.png'
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
    sc.world=b.data.worlds.new('平面天光');sc.world.use_nodes=True
    bg0=sc.world.node_tree.nodes.get('Background');bg0.inputs[0].default_value=rgb('fff8ee');bg0.inputs[1].default_value=1.186
    cut='60  二楼平面 · 剖面';sets='61  二楼平面 · 联动家具';notes='62  二楼平面 · 标注'
    for g in [cut,sets,notes]:
        cols[g]=b.data.collections.new(g);sc.collection.children.link(cols[g])
    line=mat('石墨墙线','394a50'); accent=mat('苔绿标注','086460');base=mat('剖面背景色','efece5')
    for group in [SLAB,SURF,TRIM,RAIL,STAIR,HALL,RC,RD,RE,BATH,V4]:
        for ob in cols[group].objects:
            if ob.type=='MESH':cols[sets].objects.link(ob)
    for ob in cols[DOOR].objects:
        o=ob.copy();cols[cut].objects.link(o);o.rotation_euler.z=radians(68 if ob['OpenDeg']>0 else -68)
    for g in [EXT,WALL]:
        for ob in cols[g].objects:
            if ob.name.endswith(('BowPier','BowWall')):continue
            for x0,x1,y0,y1,lo,hi in simple.get(ob.name,[]):
                if lo>.01:continue
                h=.417 if hi<1 else 1.106
                block(cut,'剖墙',paint,x0,x1,y0,y1,Z,Z+h)
                block(cut,'剖线',line,x0,x1,y0,y1,Z+h,Z+h+.016)
    for ob in cols[FIX].objects:
        for x0,x1,y0,y1,lo,hi in simple.get(ob.name,[]):
            block(cut,'窗线',teal,x0,x1,y0,y1,Z+.418,Z+.71)
    for a,c in [(-3.092,-2.021),(2.021,3.092)]:strip((cut,'窗垛'),line,front,a,c,.124,.238,Z,Z+1.104)
    strip((cut,'弧窗'),teal,arc,-2.05,2.05,.114,.096,Z,Z+.633,48)
    block(cut,'底色',base,-60,60,-60,60,-.26,-.224)
    block(cut,'挑空阴影',seam,.241,5.959,.025,2.256,1.597,1.623)
    def label(txt0,x,y,mat0=line,size=.306):
        t=b.data.curves.new(txt0,'FONT');t.body=txt0;t.align_x='CENTER';t.align_y='CENTER';t.font=fonts['simhei'];t.size=size;t.materials.append(ceil)
        ob=makeobj(txt0,t,notes);ob.location=(x,y,7.795);ob.visible_shadow=False
        w=sum(1 if ord(ch)>127 else .55 for ch in txt0)*size+.244
        box((notes,'底签'),mat0,x,y,7.775,w,size+.155,.01)
    for n,x,y in [('卧室 C',7.524,11.882),('卧室 D',7.476,4.476),('家庭房 E',-1.181,9.875),('套卫 C',8.434,9.141),('套卫 D',8.434,7.69),('套卫 E',1.413,12.531)]:
        label(n,x,y,accent)
    for n,x,y in [('一楼挑空',3.1,1.092),('休闲厅',2.819,5.569),('上三楼',.694,8.648),('下一楼',2.862,10.389),('过厅',4.482,9.046)]:label(n,x,y)
    flush()
    for ob in cols[notes].objects:ob.visible_shadow=False
    ld=b.data.lights.new('天光','AREA');ld.size=10;ld.energy=2210;ld.color=(.909,.956,1)
    ob=makeobj('天光',ld,cut);ob.location=(.831,4.645,14.35)
    for n,loc,tgt,scale in [('Plan',(2.983,6.418,37),(2.983,6.418,0),17.992),('Dollhouse',(14.614,-14.611,23.023),(2.91,6.77,3.502),20.88)]:
        cam=camera(n,loc,tgt,45);cam.data.type='ORTHO';cam.data.ortho_scale=scale;cols[cut].objects.link(cam);cols[N].objects.unlink(cam)
        cams[n]=cam
    sc.camera=cams['Plan']
    return sc
overview=plan_scene()

