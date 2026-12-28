# Linked floor plan. Furniture is shared with the main model. Generate only walls at section height.
def plan_scene():
    floor=b.data.scenes.new('一楼平面 | 正面朝下')
    floor.unit_settings.system='METRIC'
    floor.render.engine='CYCLES'
    floor.cycles.device=s.cycles.device;floor.cycles.use_denoising=True;floor.cycles.samples=40
    floor.render.resolution_x=1800;floor.render.resolution_y=1710;floor.render.resolution_percentage=100
    floor.render.filepath='//Plan.png'
    floor.view_settings.view_transform='AgX';floor.view_settings.look='AgX - Medium High Contrast'
    floor.world=b.data.worlds.new('柔和天光')
    floor.world.use_nodes=True
    ambient=floor.world.node_tree.nodes.get('Background')
    ambient.inputs[0].default_value=rgb('fff9f0');ambient.inputs[1].default_value=1.196
    groups=['30 · 平面剖切','31 · 房间名称','32 · 一楼陈设']
    structure,notes,sets=groups
    for g in groups:
        cols[g]=b.data.collections.new(g);floor.collection.children.link(cols[g])
    for group in [V1,V3,V4,V5,V6,V7,V8,V9,P]:
        for ob in cols[group].objects:
            if any(q in ob.name for q in ['轨道','束带','银灰落地帘','空调','吊柜','烟机与双眼灶','毛巾','秋色']):continue
            cols[sets].objects.link(ob)
    for ob in cols[V7].objects:
        if '烟机与双眼灶' in ob.name:
            box((structure,'灶面'),steel,-2.433,7.431,.858,1.011,.49,.045)
            for x in [-2.16,-2.705]:rod((structure,'灶面'),bla,(x,7.431,.873),(x,7.431,.909),.147,n=24)
    for ob in cols[U].objects:
        if ob.name.startswith('室内墙') or '预留区东墙' in ob.name:cols[sets].objects.link(ob)
    for ob in cols[V0].objects:
        if '木门' not in ob.name:continue
        # Omit header solids, so the bird's-eye view shows the actual openings.
        import bmesh
        bm=bmesh.new();bm.from_mesh(ob.data)
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if max((ob.matrix_world@p.co).z for p in f.verts)>2.328],context='FACES')
        me=b.data.meshes.new(ob.name+' · 门扇')
        bm.to_mesh(me);bm.free()
        for ma in ob.data.materials:me.materials.append(ma)
        leaf=makeobj(ob.name+' · 平面',me,structure);leaf.matrix_world=ob.matrix_world.copy()
    line=mat('墙体切面','4d565b',.7); muted=mat('预留空间','c2c1bc',.66);accent=mat('卧室标识','006858',.6)
    base=mat('平面背景','eeebe4',.8)
    block(structure,'底板',base,-100,100,-100,100,-.78,-.71)
    block(structure,'未标注区',muted,-4.64,0,8.016,12.35,-.217,-.019)
    for x0,x1,y0,y1 in walls:
        block(structure,'剖面',line,x0,x1,y0,y1,3.029,3.07)
    def stroke(a,c,width=.206,col=line,h=1.41):
        if abs(c[0]-a[0])<.001:h-=.003
        beam((structure,'轮廓' if col==line else '窗'),col,(*a,h/2),(*c,h/2),width,h)
    def side(t,L,cuts):
        p=0
        for left,right in cuts:
            if left>p:stroke(t(p),t(left))
            stroke(t(left),t(right),.066,teal,.83);p=right
        if L>p:stroke(t(p),t(L))
    side(lambda y:(-4.54,5.206+y),7.132,[(1.094,2.564),(4.574,6.044)])
    stroke((-4.648,12.246),(.034,12.246))
    stroke((-4.648,5.304),(-2.911,5.304))
    stroke((-2.911,5.338),(-2.911,3.05))
    side(lambda x:(-3.022+x,3.161),3.122,[(.465,2.619)])
    stroke((.095,.01),(.095,.86))
    stroke((.095,2.38),(.095,3.211))
    stroke((.095,2.38),(-1.286,2.38),.083,wal,1)
    side(lambda x:(x,13.509),10.598,[(1.14,4.532),(4.56,5.732),(7.046,9.462)])
    side(lambda x:(6.2+x,2.806),4.405,[(.881,3.359)])
    side(lambda y:(10.493,2.706+y),10.887,[(4.764,5.466),(6.194,6.896)])
    stroke((6.193,.005),(6.193,2.878))
    stroke((0,.094),(.712,.094));stroke((5.491,.094),(6.304,.094))
    for j in [-1,1]:
        stroke((3.1+2.42*j,.09),arc(2.02*j,.135,0)[:2])
    for u,v in steps(-2.02,2.02,40):stroke(arc(u,.13,0)[:2],arc(v,.13,0)[:2],.082,teal,.681)
    for i in range(6):
        x,y,z=arc(-2.02+i*.808,.13,0)
        box((structure,'弧窗'),wal,x,y,.461,.081,.124,.922)
    def label(message,x,y,h=.33,col=line):
        t=b.data.curves.new(message,'FONT');t.body=message;t.align_x='CENTER';t.align_y='CENTER'
        t.font=fonts['simhei'];t.size=h;t.materials.append(ceil)
        ob=makeobj(message,t,notes);ob.location=(x,y,5.041);ob.visible_shadow=False
        w=sum(1 if ord(ch)>127 else .5 for ch in message)*h+.268
        box((notes,'名称底色'),col,x,y,5.02,w,h+.184,.01)
    for name,x,y in [('卧室 A',7.58,11.895),('卧室 B',7.641,5.336),('套卫 A',8.001,9.244),('套卫 B',8.001,7.809)]:
        label(name,x,y,.319,accent)
    for msg,x,y in [('公卫',1.571,12.764),('后门',5.151,14.315),('厨房',-1.493,5.057),('楼梯',.681,8.972),('入户',-.84,1.47),('客厅',4.562,4.287),('餐区',3.096,2.129),('麻将区',4.211,10.192),('预留区',-2.247,10.116)]:
        label(msg,x,y,.301)
    flush()
    for ob in cols[notes].objects:ob.visible_shadow=False
    floor.collection.objects.link(cams['Plan']);floor.camera=cams['Plan'];cols[N].objects.unlink(cams['Plan'])
    ld=b.data.lights.new('天光','AREA');ld.size=11;ld.energy=1944;ld.color=(.863,.94,1)
    ob=makeobj('天光',ld,structure);ob.location=(1,5,12)
    return floor
overview=plan_scene()

