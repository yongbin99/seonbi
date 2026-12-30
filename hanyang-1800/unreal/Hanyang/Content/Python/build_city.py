"""Builds the whole city in Unreal, as the level Hanyang, from the files in <project>/Source.
In the editor: Tools > Execute Python Script... and choose this file. Running it again brings everything up to date. The level Jongno stays as it is."""
import array, importlib, json, math, os, sys, time
import unreal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_jongno as J
importlib.reload(J)  # the newest version, even if the editor has been open since before an update

LAY = json.load(open(os.path.join(J.SRC, 'city.json')))
J.LAY = LAY
WIDTH = 9  # numbers for each copy: x, y, z, turn, slope east, slope south, size along, up, across
SOLID = {'Sites', 'Houses', 'City wall', 'Lesser buildings', 'Compound walls', 'Bridges'}
# how far away small things are still drawn, in metres; the rest is always drawn
REACH = {'T_shrub': 500, 'T_azalea': 450, 'T_hedge': 500, 'T_veg': 160, 'T_pepper': 160, 'T_gourd': 200, 'T_sward': 120, 'T_grass': 120, 'T_reed': 260, 'T_lotus': 300}


def reach(folder, name):
    if name.startswith('W_w') and folder == 'Plants':
        return 130
    if folder == 'People':
        return 450
    if folder == 'Market':
        return 200 if name[:2] == 'l_' else 350 if name[:2] in ('x_', 's_') else 700
    return REACH.get(name, 0)


def present():
    """models whose file is there: the city comes in several packages, and what is missing is left out for now"""
    have = [k for k in LAY['mesh'] if os.path.exists(os.path.join(J.SRC, 'mesh', k + '.glb')) or J.EAL.does_directory_exist(J.ROOT + '/Model/' + k)]
    lost = len(LAY['mesh']) - len(have)
    if lost:
        unreal.log_warning('Hanyang: %d of %d models are not in Source/mesh. Unpack all parts of the package into the project folder and run this again; until then the city has gaps.' % (lost, len(LAY['mesh'])))
    return have


def level(mesh, axes, task):
    les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    path = J.ROOT + '/Hanyang'
    if J.EAL.does_asset_exist(path):
        les.load_level(path)
        for a in eas.get_all_level_actors():
            if 'hanyang' in [str(t) for t in a.get_editor_property('tags')]:
                eas.destroy_actor(a)
    else:
        les.new_level(path)
    yaw0, size, east = axes

    def own(a, label, folder):
        a.set_actor_label(label)
        a.set_folder_path(folder)
        a.set_editor_property('tags', ['hanyang'])
        return a

    A = array.array('f')
    with open(os.path.join(J.SRC, 'city.bin'), 'rb') as f:
        A.frombytes(f.read())
    if sys.byteorder != 'little':
        A.byteswap()
    seen, n = {}, 0
    for folder, name, first, count in LAY['index']:
        task.enter_progress_frame(1, 'placing ' + folder.lower())
        start = seen.get(name, 0) if folder == 'People' else 0
        if folder == 'People':
            seen[name] = start + count
        if name not in mesh:
            continue
        if folder == 'Ground':
            a = own(eas.spawn_actor_from_object(mesh[name], unreal.Vector(0, 0, 0), unreal.Rotator(roll=0, pitch=0, yaw=yaw0)), name, 'Ground')
            a.set_actor_scale3d(unreal.Vector(size, size, size))
            if name.startswith(('U_lit', 'U_pud', 'U_ditch', 'C_water', 'C_river')):
                a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
            continue
        solid = folder in SOLID or folder == 'Market' and (name[:2] in ('d_', 's_') or name[:3] == 'x_y' or name == 'x_brg')
        a = own(eas.spawn_actor_from_class(unreal.Actor, unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0)), name, folder)
        c = J.copies(a, mesh, name, unreal.ComponentMobility.STATIC, folder == 'People', solid)
        if folder in ('Plants', 'Trees', 'Woods'):
            try:  # leaves are costly to trace and add little to the bounced light
                c.set_editor_property('visible_in_ray_tracing', False)
            except Exception as e:
                unreal.log_warning('Hanyang: %s: traced as before (%s)' % (name, e))
        far = reach(folder, name)
        if far:
            try:
                c.set_cull_distances(int(far * 80), int(far * 100))
            except Exception as e:
                unreal.log_warning('Hanyang: %s: drawn at every distance (%s)' % (name, e))
        T = []
        for i in range(first * WIDTH, (first + count) * WIDTH, WIDTH):
            x, y, z, r, ge, gs, sx, sy, sz = A[i:i + WIDTH]
            yaw = -r + math.radians(yaw0)
            if ge or gs:
                rot = unreal.MathLibrary.make_rot_from_zx(unreal.Vector(-ge, -gs, 1), unreal.Vector(math.cos(yaw), math.sin(yaw), 0))
            else:
                rot = unreal.Rotator(roll=0, pitch=0, yaw=math.degrees(yaw))
            if east == 'y':  # the importer laid the length of the models along its second axis
                sx, sz = sz, sx
            T.append(unreal.Transform(location=unreal.Vector(x * 100, z * 100, y * 100), rotation=rot, scale=unreal.Vector(size * sx, size * sz, size * sy)))
        c.add_instances(T, False, True)
        n += count
        if folder == 'People':
            for i in range(count):
                for k, v in enumerate(LAY['dye'][name][start + i]):
                    c.set_custom_data_value(i, k, v, False)
    if all(m[0] in mesh for m in LAY['movers']):
        J.walkers(eas, own, mesh, axes)
    J.setting(eas, own, LAY['views'])
    les.save_current_level()
    return n


def run():
    names, t0 = present(), time.time()
    with unreal.ScopedSlowTask(len(names) * 2 + len(LAY['index']) + 20, 'Building the whole city') as task:
        task.make_dialog(True)
        task.enter_progress_frame(5, 'pictures')
        tex = J.textures()
        # a batch at a time, so that a stop in between loses little: what is finished is not done again
        marker, fresh = J.meshes(['marker'], task)
        uv = marker['marker'].get_static_mesh_description(0)
        v = uv.get_vertex_instance_uv(unreal.VertexInstanceID(0), 1)
        axes = J.turned(marker['marker'])
        task.enter_progress_frame(5, 'surfaces')
        mats = J.surfaces(tex, abs(v.x - v.y) > .05, axes)
        for n in fresh:
            J.finish(n, marker[n], mats)
        mesh = {}
        todo = [n for n in names if n != 'marker']
        for i in range(0, len(todo), 40):
            got, fresh = J.meshes(todo[i:i + 40], task)
            for n in fresh:
                task.enter_progress_frame(1, 'finishing ' + n)
                J.finish(n, got[n], mats)
            mesh.update(got)
            if fresh:
                unreal.log('Hanyang: %d of %d models ready after %d minutes' % (len(mesh), len(todo), (time.time() - t0) / 60))
                try:
                    unreal.SystemLibrary.collect_garbage()
                except Exception:
                    pass
        n = level(mesh, axes, task)
    for m in (J.walk_script, J.crowd_script):
        m.start()
    unreal.log('Hanyang: the city is ready, %d copies of %d models, %d minutes' % (n, len(mesh), (time.time() - t0) / 60))


if __name__ == '__main__':
    run()
