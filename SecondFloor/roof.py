# Trim only geometry below the intersection of existing slopes.
# Clip every face against the open interior under the main and west gables.
# All data in this stage is still stored in world coordinates.
def cutroof(ob,planes):
    import bmesh
    bm=bmesh.new();bm.from_mesh(ob.data)
    for origin,normal in planes:
        # Split crossing polygons before removing regions on the inside.
        bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=origin,plane_no=normal,dist=.00001)
    def inside(v):
        return all((v-V(o)).dot(V(n))<-.000001 for o,n in planes)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if inside(f.calc_center_median())],context='FACES')
    bm.to_mesh(ob.data);bm.free();ob.data.update()
main=[((0,0,6.426),(-3.22/3.1,0,1)),((6.2,0,6.426),(3.22/3.1,0,1)),((.023,0,0),(-1,0,0))]
west=[((0,5.2,6.45),(0,-3.06/3.575,1)),((0,12.35,6.45),(0,3.06/3.575,1)),((3.061,0,0),(1,0,0))]
for group in [G,K]:
    for ob in list(cols[group].objects):
        if '入户横坡' in ob.name or '横翼' in ob.name:cutroof(ob,main)
        if '主楼' in ob.name or '入户横坡' in ob.name:cutroof(ob,west)
        if len(ob.data.vertices)==0:b.data.objects.remove(ob,do_unlink=True)

