"""Builds the Jongno crossing in Unreal from the files in <project>/Source.
In the editor: Tools > Execute Python Script... and choose this file. Running it again brings everything up to date."""
import importlib, json, math, os, re, sys
import unreal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crowd as crowd_script
import walk as walk_script
for _m in (walk_script, crowd_script):  # the newest version, even if the editor has been open since before an update
    _m.stop()
    importlib.reload(_m)

ROOT = '/Game/Hanyang'
SRC = os.path.join(unreal.SystemLibrary.get_project_directory(), 'Source')
EAL = unreal.EditorAssetLibrary
MEL = unreal.MaterialEditingLibrary
TOOLS = unreal.AssetToolsHelpers.get_asset_tools()


DONE = os.path.join(unreal.SystemLibrary.get_project_directory(), 'Saved', 'hanyang_done.json')
LAY = json.load(open(os.path.join(SRC, 'layout.json')))
CUT = [70, 71, 72, 73, 74, 75, 76, 77, 80, 100]          # leaves and grasses, cut out of their picture
HAIR = [110, 111]                                         # hair and horsehair gauze, cut out too
TINTED = {41: 40, 112: 12, 113: 12}                       # surfaces that borrow another picture


def done():
    try:
        return json.load(open(DONE))
    except (OSError, ValueError):
        return {}


def note(kind, name, mark):
    d = done()
    d.setdefault(kind, {})[name] = mark
    os.makedirs(os.path.dirname(DONE), exist_ok=True)
    json.dump(d, open(DONE, 'w'))


def bring_in(files, folder):
    tasks = []
    for f in files:
        t = unreal.AssetImportTask()
        t.set_editor_property('filename', f)
        t.set_editor_property('destination_path', folder(f))
        t.set_editor_property('automated', True)
        t.set_editor_property('replace_existing', True)
        t.set_editor_property('save', True)
        tasks.append(t)
    TOOLS.import_asset_tasks(tasks)


def stem(f):
    return os.path.splitext(os.path.basename(f))[0]


def textures():
    """only pictures that are new or changed are imported again"""
    old, out = done().get('tex', {}), {}
    for f, mark in LAY['tex'].items():
        n = stem(f)
        path = ROOT + '/Tex/' + n
        if old.get(f) != mark or not EAL.does_asset_exist(path):
            bring_in([os.path.join(SRC, 'tex', f)], lambda _: ROOT + '/Tex')
            t = unreal.load_asset(path)
            if not t:
                raise RuntimeError('picture was not imported: ' + n)
            if n[0] == 'n':
                t.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_NORMALMAP)
                t.set_editor_property('srgb', False)
            elif n[0] == 'v':  # movement of the figures: numbers, not a picture. No blending between neighbours, no smaller copies
                fine = n == 'v00'  # places need 16 bits, directions 8
                t.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_HDR if fine else unreal.TextureCompressionSettings.TC_VECTOR_DISPLACEMENTMAP)
                for k, v in dict(srgb=False, filter=unreal.TextureFilter.TF_NEAREST, mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS, never_stream=True, virtual_texture_streaming=False).items():
                    t.set_editor_property(k, v)
            elif n[0] == 'm':
                t.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_MASKS)
                t.set_editor_property('srgb', False)
            EAL.save_loaded_asset(t)
            note('tex', f, mark)
        out[n] = unreal.load_asset(path)
    return out


def new_asset(name, cls, factory):
    path = ROOT + '/Mat/' + name
    return unreal.load_asset(path) if EAL.does_asset_exist(path) else TOOLS.create_asset(name, ROOT + '/Mat', cls, factory)


class Graph:
    """short names for building a material"""

    def __init__(self, name):
        self.m = new_asset(name, unreal.Material, unreal.MaterialFactoryNew())
        MEL.delete_all_material_expressions(self.m)
        self.m.set_editor_property('two_sided', True)
        for k in ('used_with_nanite', 'used_with_instanced_static_meshes'):
            self.m.set_editor_property(k, True)
        self.y = 0
        self.zero = None

    def ex(self, cls, x=0, **kw):
        self.y += 140
        e = MEL.create_material_expression(self.m, getattr(unreal, 'MaterialExpression' + cls), x, self.y)
        for k, v in kw.items():
            e.set_editor_property(k, v)
        return e

    def join(self, a, b, pin='', out=''):
        if isinstance(a, tuple):
            a, out = a
        if not MEL.connect_material_expressions(a, out, b, pin):
            raise RuntimeError('could not connect %s to %s.%s' % (a.get_name(), b.get_name(), pin))
        return b

    def node(self, a):
        return self.ex('Constant', r=float(a)) if isinstance(a, (int, float)) else a

    def two(self, cls, a, b, x=0, pins=('A', 'B')):
        e = self.ex(cls, x)
        self.join(self.node(a), e, pins[0])
        return self.join(self.node(b), e, pins[1])

    def mix(self, a, b, f):
        e = self.two('LinearInterpolate', a, b)
        return self.join(self.node(f), e, 'Alpha')

    def mul(self, a, b):
        return self.two('Multiply', a, b)

    def add(self, a, b):
        return self.two('Add', a, b)

    def less(self, a, b):
        return self.two('Subtract', a, b)

    def number(self, name, v):
        return self.ex('ScalarParameter', -1500, parameter_name=name, default_value=v)

    def mask(self, a, pins):
        return self.join(a, self.ex('ComponentMask', **{k: k in pins for k in 'rgba'}))

    def tint(self):
        """red and green in the second UV set, blue in the third, each stored as sqrt(c/8). FlipTint undoes an importer that turns V over"""
        rg, b = self.ex('TextureCoordinate', -1700, coordinate_index=1), self.ex('TextureCoordinate', -1700, coordinate_index=2)
        green = self.mask(rg, 'g')
        pick = self.mix(green, self.join(green, self.ex('OneMinus')), self.number('FlipTint', 0))
        root = self.two('AppendVector', self.two('AppendVector', self.mask(rg, 'r'), pick), self.mask(b, 'r'))
        return self.mul(self.mul(root, root), 8.0)

    def turned(self, v, source, target='WORLD'):
        """a direction from the space of the copy (INSTANCE) or of the surface (TANGENT) into that of the world"""
        def member(kind, *words):
            for w in words:
                for k in dir(kind):
                    if k.startswith('TRANSFORM') and w in k:
                        return getattr(kind, k)
            raise RuntimeError('no %s among %s' % (words, dir(kind)))
        words = ('INSTANCE', 'PARTICLE') if source == 'INSTANCE' else (source,)
        return self.join(v, self.ex('Transform', transform_source_type=member(unreal.MaterialVectorCoordTransformSource, *words), transform_type=member(unreal.MaterialVectorCoordTransform, target)))

    def movement(self, tex, axes):
        """32 moments of a loop lie side by side in the sheets v00 (how far a point is from its place at rest) and v01 (where it faces).
        The fourth UV set says where a point finds itself there, the third how far 1 reaches. Numbers 9 and 10 of the copy: loops per second, start.
        Returns the offset in the world and the direction the moved surface faces"""
        yaw, size, _ = axes
        c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        at, more = self.ex('TextureCoordinate', -1700, coordinate_index=3), self.ex('TextureCoordinate', -1700, coordinate_index=2)
        flip = self.number('FlipTint', 0)

        def right(v):
            return self.mix(v, self.join(v, self.ex('OneMinus')), flip)
        u, v, reach = self.mask(at, 'r'), right(self.mask(at, 'g')), right(self.mask(more, 'g'))
        rate, start = (self.ex('PerInstanceCustomData', data_index=i, const_default_value=0.0) for i in (9, 10))
        f = self.mul(self.join(self.add(self.mul(self.ex('Time'), rate), start), self.ex('Frac')), 32.0)
        i = self.join(f, self.ex('Floor'))
        blend = self.less(f, i)
        spots = [self.two('AppendVector', self.add(u, self.join(self.mul(self.add(i, k), 1 / 32), self.ex('Frac'))), v) for k in (0.0, 1.0)]

        def both(sheet):
            got = []
            for p in spots:
                e = self.ex('TextureSample', -900, texture=tex[sheet], sampler_type=S.SAMPLERTYPE_LINEAR_COLOR)
                e.set_editor_property('mip_value_mode', unreal.TextureMipValueMode.TMVM_MIP_LEVEL)
                e.set_editor_property('const_mip_value', 0)
                got.append((self.join(p, e, 'UVs'), 'RGB'))
            d = self.mul(self.less(self.mix(got[0], got[1], blend), .5), 2.0)
            # east, south, up as the importer placed the axes of the model
            x, y, z = (self.mask(d, k) for k in 'rgb')
            return self.two('AppendVector', self.two('AppendVector', self.add(self.mul(x, c), self.mul(y, s)), self.less(self.mul(y, c), self.mul(x, s))), z)
        offset = self.turned(self.mul(both('v00'), self.mul(reach, 100.0 / size)), 'INSTANCE')
        faces = self.join(self.turned(both('v01'), 'INSTANCE'), self.ex('VertexInterpolator'))
        return offset, self.join(faces, self.ex('Normalize'))

    def swung(self, relief, faces):
        """the fine relief of a surface, turned the way the movement has turned the surface"""
        a = self.join(self.ex('VertexNormalWS'), self.ex('Normalize'))
        v = self.turned(relief, 'TANGENT')
        half = self.add(a, faces)
        low = self.two('Max', self.add(self.two('DotProduct', a, faces), 1.0), .08)
        part = self.two('Divide', self.two('DotProduct', half, v), low)
        return self.add(self.less(v, self.mul(half, part)), self.mul(self.mul(faces, 2.0), self.two('DotProduct', a, v)))

    def end(self, **out):
        for k, e in out.items():
            e, pin = e if isinstance(e, tuple) else (self.node(e), '')
            if not MEL.connect_material_property(e, pin, getattr(unreal.MaterialProperty, 'MP_' + k)):
                raise RuntimeError('could not connect ' + k)
        MEL.recompile_material(self.m)
        EAL.save_loaded_asset(self.m)
        return self.m


S = unreal.MaterialSamplerType


def master(tex, name='M_Surface', cut=False, leaf=False, dye=None, skin=False, move=None):
    """colour picture x tint of the vertex; paint only where the mask says so. dye: which of the two cloth colours of a figure (0 or 1). move: how the importer placed the axes, for figures that move"""
    g = Graph(name)
    if cut:
        g.m.set_editor_property('blend_mode', unreal.BlendMode.BLEND_MASKED)
        g.m.set_editor_property('opacity_mask_clip_value', .4)
    if leaf:
        g.m.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE)
    if skin:
        g.m.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_PREINTEGRATED_SKIN)
    uv = g.mul(g.ex('TextureCoordinate', -1500, coordinate_index=0), g.two('AppendVector', g.number('ScaleU', 1), g.number('ScaleV', 1)))

    def picture(name, t, kind):
        return g.join(uv, g.ex('TextureSampleParameter2D', -900, parameter_name=name, texture=t, sampler_type=kind), 'UVs')
    colour = picture('Colour', tex['a01'], S.SAMPLERTYPE_COLOR)
    normal = picture('Relief', tex['n01'], S.SAMPLERTYPE_NORMAL)
    mask = picture('Mask', tex['m01'], S.SAMPLERTYPE_MASKS)
    tint = g.tint()
    part = g.mix((mask, 'G'), 1.0, g.number('Everywhere', 1))
    base = g.mix((colour, 'RGB'), g.mul((colour, 'RGB'), tint), part)
    if dye is not None:
        # every figure carries its own two cloth colours: numbers 0-2 and 3-5 of the instance
        # (6-8: the tone of the skin)
        base = g.mul(base, g.ex('PerInstanceCustomData3Vector', data_index=dye * 3, const_default_value=unreal.LinearColor(1, 1, 1, 1)))
    # nothing in the street is whiter than fresh paper: brighter colours lose their texture in the sun
    base = g.mul(g.two('Min', g.mul(base, g.number('Tone', .9)), g.number('Whitest', .74), pins=('A', 'B')), 1.0)
    rough = g.mix((mask, 'R'), g.number('RoughValue', .85), g.number('RoughFixed', 0))
    relief = g.mix(g.ex('Constant3Vector', constant=unreal.LinearColor(0, 0, 1, 1)), (normal, 'RGB'), g.number('ReliefAmount', 1))
    if skin:  # pores and fine lines, laid many times over the face
        fine = g.join(g.mul(g.ex('TextureCoordinate', -1500, coordinate_index=0), 14.0), g.ex('TextureSample', texture=tex['n59'], sampler_type=S.SAMPLERTYPE_NORMAL), 'UVs')
        relief = g.mix(relief, (fine, 'RGB'), .35)
    offset = None
    if move:
        g.m.set_editor_property('tangent_space_normal', False)
        try:  # nobody's hand or foot is further from its place at rest than this: lets the engine leave out what is not in view
            g.m.set_editor_property('max_world_position_offset_displacement', 100.0)
        except Exception as e:
            unreal.log_warning('Hanyang: limit of movement not set (%s)' % e)
        offset, faces = g.movement(tex, move)
        relief = g.swung(relief, faces)
    out = dict(BASE_COLOR=base, ROUGHNESS=rough, SPECULAR=g.number('Shine', .4), NORMAL=relief, EMISSIVE_COLOR=g.mul(tint, g.number('Glow', 0)), METALLIC=g.number('Metal', 0))
    if offset:
        out['WORLD_POSITION_OFFSET'] = offset
    if cut:
        out['OPACITY_MASK'] = (colour, 'A')
    if leaf:
        out['SUBSURFACE_COLOR'] = g.mul(g.mul(base, g.ex('Constant3Vector', constant=unreal.LinearColor(1.0, 1.0, .45, 1))), .32)
    if skin:
        out['SUBSURFACE_COLOR'] = g.mul(base, g.ex('Constant3Vector', constant=unreal.LinearColor(.75, .30, .20, 1)))
        out['OPACITY'] = .55
    return g.end(**out)


def ground(tex):
    """trodden earth, churned mud and loose crumbs, mixed by the three numbers stored in the ground (mud, loose, wet); laid out by place, not by UV.
    Loose from 1 to 2 is the shingle and sand of a river bank. A fourth number says what grows there: up to 1 undergrowth, from 1 to 2 bare granite, down to -1 a field in rows"""
    g = Graph('M_Ground')
    place = g.mask(g.ex('WorldPosition'), 'rg')
    three = g.tint()
    mud, loose, wet = (g.mask(three, k) for k in 'rgb')

    def tile(n, size, kind, **more):
        return g.join(g.mul(place, 1.0 / size), g.ex('TextureSample', texture=tex[n], sampler_type=kind, **more), 'UVs')
    C, N = S.SAMPLERTYPE_COLOR, S.SAMPLERTYPE_NORMAL
    size = {'150': 286.0, '151': 364.0, '152': 222.0}
    a, b, c = (tile('a' + k, v, C) for k, v in size.items())
    na, nb, nc = (tile('n' + k, v, N) for k, v in size.items())
    broad = tile('a150', 3333.0, C)
    patches = g.add((tile('a151', 1170.0, C), 'A'), (tile('a152', 4100.0, C), 'A'))

    def edge(v, h):  # the higher grains of a picture come through first
        return g.join(g.add(g.mul(g.less(g.add(v, g.mul((h, 'A'), .7)), .85), 4.0), .5), g.ex('Saturate'))
    m = edge(mud, b)
    k = g.mul(edge(loose, c), g.join(m, g.ex('OneMinus')))

    def three_way(x, y, z):
        return g.mix(g.mix((x, 'RGB'), (z, 'RGB'), k), (y, 'RGB'), m)
    colour = g.mul(three_way(a, b, c), g.mul(g.less(1.0, g.mul(wet, .55)), g.add(g.mul((broad, 'A'), .5), .78)))
    # damp and trampled places dark, dust and ash pale
    f = g.join(g.add(g.mul(g.less(patches, 1.0), 1.5), .5), g.ex('Saturate'))
    colour = g.mul(colour, g.mix(g.ex('Constant3Vector', constant=unreal.LinearColor(.62, .62, .64, 1)), g.ex('Constant3Vector', constant=unreal.LinearColor(1.24, 1.18, 1.06, 1)), f))
    relief = three_way(na, nb, nc)
    shared = getattr(unreal.SamplerSourceMode, 'SSM_WRAP_WORLD_GROUP_SETTINGS', None)
    if shared is not None and 'a10' in tex and 'n10' in tex:  # a material may use 16 samplers of its own; these three share one
        bank = g.join(g.add(loose, -1.0), g.ex('Saturate'))
        sand, shingle = tile('a10', 260.0, C, sampler_source=shared), tile('a09', 310.0, C, sampler_source=shared)
        here = g.join(g.mul(bank, 3.0), g.ex('Saturate'))
        coarse = g.join(g.add(g.mul(bank, -4.0), 3.4), g.ex('Saturate'))
        bed = g.mul(g.mix((sand, 'RGB'), (shingle, 'RGB'), coarse), g.ex('Constant3Vector', constant=unreal.LinearColor(1.05, 1.02, .94, 1)))
        colour, relief = g.mix(colour, bed, here), g.mix(relief, (tile('n10', 260.0, N, sampler_source=shared), 'RGB'), here)
    if 'a154' in tex:
        grows = g.mask(g.ex('TextureCoordinate', -1700, coordinate_index=2), 'g')
        grows = g.mix(grows, g.join(grows, g.ex('OneMinus')), g.number('FlipTint', 0))

        def reach(v, h, k):  # the same rule as edge(), k: how much the relief of the picture counts
            v = g.join(v, g.ex('Saturate'))
            return g.join(g.add(g.mul(g.less(g.add(v, g.mul((h, 'A'), k)), .5 + k / 2), 4.0), .5), g.ex('Saturate'))
        turf, rock, field = (tile('a' + k, v, C) for k, v in (('154', 310.0), ('155', 900.0), ('156', 280.0)))
        over = [(field, tile('n156', 280.0, N), reach(g.mul(grows, -1.0), tile('a151', 1170.0, C), .4)),
                (turf, tile('n154', 310.0, N), reach(grows, turf, .7)),
                (rock, tile('n155', 900.0, N), reach(g.less(grows, 1.0), rock, .5))]
        for p, n, f in over:
            colour, relief = g.mix(colour, (p, 'RGB'), f), g.mix(relief, (n, 'RGB'), f)
    return g.end(BASE_COLOR=g.mul(colour, g.number('Tone', .85)), NORMAL=relief, ROUGHNESS=g.less(.95, g.mul(wet, .62)))


def water(tex):
    g = Graph('M_Water')
    place = g.mask(g.ex('WorldPosition'), 'rg')
    waves = []
    for size, u, v in ((420.0, .012, .006), (260.0, -.007, .011)):
        t = g.join(g.mul(place, 1.0 / size), g.ex('Panner', speed_x=u, speed_y=v), 'Coordinate')
        waves.append((g.join(t, g.ex('TextureSample', texture=tex['n150'], sampler_type=S.SAMPLERTYPE_NORMAL), 'UVs'), 'RGB'))
    flat = g.ex('Constant3Vector', constant=unreal.LinearColor(0, 0, 1, 1))
    return g.end(BASE_COLOR=g.mul(g.tint(), .7), ROUGHNESS=.13, SPECULAR=.3, NORMAL=g.mix(flat, g.mix(waves[0], waves[1], .5), .16))


def surfaces(tex, flip, axes):
    """one material for each surface, and a second one with movement for those that people and animals are made of"""
    plain = master(tex)
    leaves, hair = master(tex, 'M_Leaf', cut=True, leaf=True), master(tex, 'M_Cut', cut=True)
    dyed = [master(tex, 'M_Dyed%d' % i, dye=i) for i in (0, 1)]
    skin = master(tex, 'M_Skin', dye=2, skin=True)
    moved = dict(plain=master(tex, 'M_Move', move=axes), hair=master(tex, 'M_MoveCut', cut=True, move=axes), skin=master(tex, 'M_MoveSkin', dye=2, skin=True, move=axes),
                 dyed=[master(tex, 'M_MoveDyed%d' % i, dye=i, move=axes) for i in (0, 1)])
    num = {'FlipTint': 1.0 if flip else 0.0}
    own = {}
    for n, m in ((150, ground(tex)), (153, water(tex))):
        own[n] = m
    out, walk = {}, {}
    pictured = sorted({int(k[1:]) for k in tex if k[0] == 'a'} | {41, 112, 113} | set(own))
    todo = [(n, False) for n in pictured if n not in (151, 152, 154, 155, 156)] + [(n, True) for n in LAY['shells']]
    for n, go in todo:
        i = new_asset(('MV_%02d' if go else 'MI_%02d') % n, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
        if go:  # animals wear the first cloth colour as the colour of their coat
            up = moved['hair'] if n in HAIR else moved['dyed'][n - 112] if n in (112, 113) else moved['dyed'][0] if n == 57 else moved['skin'] if 121 <= n <= 129 else moved['plain']
        MEL.set_material_instance_parent(i, up if go else own.get(n) or (leaves if n in CUT else hair if n in HAIR else dyed[n - 112] if n in (112, 113) else skin if 121 <= n <= 129 else plain))
        v, pics = dict(num), {}
        if n not in own:
            k = TINTED.get(n, n)
            pics['Colour'] = 'a%02d' % k
            if 'n%02d' % k in tex:
                pics['Relief'] = 'n%02d' % k
            else:
                v['ReliefAmount'] = 0.0
            if 'm%02d' % k in tex:
                pics['Mask'] = 'm%02d' % k
            else:
                v['RoughFixed'] = 1.0
            if n == 4:
                v['Everywhere'] = 0.0  # painted wood: bare where the paint has worn off
            if n == 13:
                v['Metal'] = .85
            if n == 42:
                v['ScaleV'] = 0.344186
            if n == 41:
                v['Glow'] = 2.0
            if 121 <= n <= 129:
                v['RoughValue'] = .58
            if n in HAIR:
                v['RoughValue'], v['Shine'] = (.9, .05) if n == 111 else (.55, .3)  # horsehair gauze is dull
            if n in CUT:
                v['RoughValue'], v['Shine'] = .85, .12  # no white glare on leaves against the sun
            if n in (8, 9, 12, 54, 55, 56, 58):
                v['Shine'] = .2
        for k, t in pics.items():
            MEL.set_material_instance_texture_parameter_value(i, k, tex[t])
        for k, t in v.items():
            MEL.set_material_instance_scalar_parameter_value(i, k, t)
        MEL.update_material_instance(i)
        EAL.save_loaded_asset(i)
        (walk if go else out)[n] = i
    return out, walk


def one_mesh(k):
    found = [a for a in (unreal.load_asset(p) for p in EAL.list_assets(ROOT + '/Model/' + k, True)) if isinstance(a, unreal.StaticMesh)]
    if len(found) != 1:
        raise RuntimeError('%s: expected one mesh, found %d' % (k, len(found)))
    return found[0]


def meshes(names, task=None):
    """imports what is new or changed. Returns all models and the names of the fresh ones"""
    old, fresh, out = done().get('mesh', {}), [], {}
    for k in names:
        if task:
            task.enter_progress_frame(1, k)
        if old.get(k) != LAY['mesh'][k] or not EAL.does_directory_exist(ROOT + '/Model/' + k):
            bring_in([os.path.join(SRC, 'mesh', k + '.glb')], lambda _: ROOT + '/Model/' + k)
            fresh.append(k)
        out[k] = one_mesh(k)
    return out, fresh


def finish(name, mesh, mats):
    go = name in LAY['moving']
    mats = mats[1 if go else 0]
    for i, s in enumerate(mesh.get_editor_property('static_materials')):
        n = str(s.get_editor_property('imported_material_slot_name')) + ' ' + str(s.get_editor_property('material_slot_name'))
        hit = re.search(r'L(\d{2,3})(?!\d)', n)
        if not hit or int(hit.group(1)) not in mats:
            raise RuntimeError('%s: unknown surface %s' % (name, n))
        mesh.set_material(i, mats[int(hit.group(1))])
    sub = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
    if name in LAY['ground'] or go:
        b = sub.get_lod_build_settings(mesh, 0)
        b.set_editor_property('use_full_precision_u_vs', True)
        if go:  # Nanite keeps four UV sets, and the figures need all of them
            b.set_editor_property('generate_lightmap_u_vs', False)
        sub.set_lod_build_settings(mesh, 0, b)
    nan = sub.get_nanite_settings(mesh)
    nan.set_editor_property('enabled', True)
    if go:
        if sub.get_num_uv_channels(mesh, 0) < 4:
            raise RuntimeError('%s: the importer lost the UV set with the movement' % name)
        try:  # a simplified figure keeps the places of its points in the movement sheet, not something in between
            nan.set_editor_property('lerp_u_vs', False)
        except Exception as e:
            unreal.log_warning('Hanyang: %s: UV setting left as it was (%s)' % (name, e))
    if name[:2] in ('T_', 'W_'):
        for shape in ('PRESERVE_AREA',):  # thin leaves keep their mass in the distance
            try:
                nan.set_editor_property('shape_preservation', getattr(unreal.NaniteShapePreservation, shape))
            except Exception:
                try:
                    nan.set_editor_property('preserve_area', True)
                except Exception:
                    pass
    # what one walks on and bumps into is the simplified stand-in: let it leave the true shape by 3 to 5 cm at most, however large the model is
    b = mesh.get_bounding_box()
    x, y, z = b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z
    span = math.sqrt(2.0 * (x * y + y * z + z * x)) * .01
    try:
        nan.set_editor_property('fallback_target', unreal.NaniteFallbackTarget.RELATIVE_ERROR)
        nan.set_editor_property('fallback_relative_error', min(1.0, (3.0 if name in LAY['ground'] else 5.0) / max(span, .01)))
    except Exception as e:
        unreal.log_warning('Hanyang: %s: stand-in left as it was (%s)' % (name, e))
    sub.set_nanite_settings(mesh, nan, True)
    body = mesh.get_editor_property('body_setup')
    if body:
        body.set_editor_property('collision_trace_flag', unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    EAL.save_loaded_asset(mesh)
    note('mesh', name, LAY['mesh'][name])


def turned(mesh):
    """How the importer placed the axes, read from a box of 1 x 2 x 3 m (east, up, south). Returns turn about the vertical, size factor, which axis is east-west"""
    b = mesh.get_bounding_box()
    lo, hi = b.min, b.max
    ext = [hi.x - lo.x, hi.y - lo.y, hi.z - lo.z]
    f = ext[2] / 200.0
    if abs(ext[0] / f - 100) < 2:
        east, south = (1 if hi.x > -lo.x else -1), (1 if hi.y > -lo.y else -1)
        if east != south:
            raise RuntimeError('the importer mirrored the models: %s %s' % (lo, hi))
        return (0.0 if east > 0 else 180.0), 1 / f, 'x'
    if abs(ext[1] / f - 100) < 2:
        east, south = (1 if hi.y > -lo.y else -1), (1 if hi.x > -lo.x else -1)
        if east == south:
            raise RuntimeError('the importer mirrored the models: %s %s' % (lo, hi))
        return (-90.0 if east > 0 else 90.0), 1 / f, 'y'
    raise RuntimeError('unexpected size of the test box: %s' % ext)


def copies(a, mesh, name, mobility, numbers, solid):
    """gives an actor a component that can hold copies of a model"""
    a.root_component.set_editor_property('mobility', mobility)
    sds = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    root = sds.k2_gather_subobject_data_for_instance(a)[0]
    sds.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=root, new_class=unreal.InstancedStaticMeshComponent))
    c = a.get_component_by_class(unreal.InstancedStaticMeshComponent)
    if not c:
        raise RuntimeError('no place for copies of ' + name)
    c.set_editor_property('mobility', mobility)
    c.set_static_mesh(mesh[name])
    if not solid:
        c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    if numbers:
        c.set_editor_property('num_custom_data_floats', 11)
    if name in LAY['moving']:
        try:  # far away the figures hold still, which saves much work
            c.set_editor_property('world_position_offset_disable_distance', 9000 if mobility == unreal.ComponentMobility.MOVABLE else 4500)
        except Exception as e:
            unreal.log_warning('Hanyang: distance of movement left as it was (%s)' % e)
    return c


def walkers(eas, own, mesh, axes):
    """those who walk: an actor each, moved along its way by crowd.py while the level is played"""
    yaw0, size, _ = axes
    ways = crowd_script.ways(LAY['ways'], yaw0)
    who = [dict(way=m[1], s=m[2], beast=m[0][:2] == 'A_' and m[0] not in ('A_dog', 'A_rat') or m[0] in ('P_rid0', 'P_rid1', 'P_min0', 'P_cou0'), late=m[8], off=m[9]) for m in LAY['movers']]
    for i, (n, w, s0, da, db, t, s, rate, start, _) in enumerate(LAY['movers']):
        loc, rot = crowd_script.place(ways[w], who[i], 0.0)
        a = own(eas.spawn_actor_from_class(unreal.Actor, loc, rot), n, 'Walkers')
        a.set_editor_property('tags', ['hanyang', 'walk', 'w%d' % i])
        c = copies(a, mesh, n, unreal.ComponentMobility.MOVABLE, True, False)
        c.set_editor_property('generate_overlap_events', False)
        a.set_actor_location_and_rotation(loc, rot, False, True)
        c.add_instances([unreal.Transform(location=unreal.Vector(0, 0, 0), rotation=unreal.Rotator(0, 0, 0), scale=unreal.Vector(size * s, size * s, size * s))], False, False)
        for k, v in enumerate(da + db + t + [rate, start]):
            c.set_custom_data_value(0, k, v, k == 10)
    json.dump(dict(ways=ways, walkers=who), open(crowd_script.DATA, 'w'))


def setting(eas, own, views):
    """sun, sky, haze, camera and the places to look from"""
    def light(cls, label, pos=(0, 0, 0), rot=(0, 0, 0)):
        return own(eas.spawn_actor_from_class(cls, unreal.Vector(*pos), unreal.Rotator(roll=rot[0], pitch=rot[1], yaw=rot[2])), label, 'Light')
    sun = light(unreal.DirectionalLight, 'Sun', (0, 0, 8000), (0, -38, 35)).get_component_by_class(unreal.DirectionalLightComponent)
    sun.set_editor_property('mobility', unreal.ComponentMobility.MOVABLE)
    sun.set_editor_property('intensity', 75000.0)
    sun.set_editor_property('atmosphere_sun_light', True)
    light(unreal.SkyAtmosphere, 'Sky')
    light(unreal.VolumetricCloud, 'Clouds')
    sky = light(unreal.SkyLight, 'Sky light', (0, 0, 8000)).get_component_by_class(unreal.SkyLightComponent)
    sky.set_editor_property('mobility', unreal.ComponentMobility.MOVABLE)
    sky.set_editor_property('real_time_capture', True)
    sky.set_editor_property('intensity', 1.25)
    fog = light(unreal.ExponentialHeightFog, 'Haze', (0, 0, 3000)).get_component_by_class(unreal.ExponentialHeightFogComponent)
    fog.set_editor_property('fog_density', .004)
    fog.set_editor_property('fog_cutoff_distance', 900000.0)  # past the last hills: haze over the sky makes a dark blue band on the horizon
    fog.set_editor_property('enable_volumetric_fog', True)
    # the camera: softer contrast, and the eye opens up in the shade of the shops
    vol = light(unreal.PostProcessVolume, 'Picture')
    vol.set_editor_property('unbound', True)
    pp = vol.get_editor_property('settings')
    for k, v in dict(auto_exposure_method=unreal.AutoExposureMethod.AEM_HISTOGRAM, auto_exposure_min_brightness=10.0, auto_exposure_max_brightness=14.5, auto_exposure_bias=.2,
                     film_slope=.80, film_toe=.50, film_shoulder=.30, color_saturation=unreal.Vector4(.92, .92, .92, 1), indirect_lighting_intensity=1.4,
                     white_temp=5700.0, lumen_skylight_leaking=.03, local_exposure_highlight_contrast_scale=.75, local_exposure_shadow_contrast_scale=.70, vignette_intensity=.2).items():
        try:
            pp.set_editor_property('override_' + k, True)
            pp.set_editor_property(k, v)
        except Exception as e:  # a name that this version of the engine does not know
            unreal.log_warning('Hanyang: picture setting %s left as it was (%s)' % (k, e))
    vol.set_editor_property('settings', pp)
    for n, x, y, z, a, b, c in views:
        eye, at = unreal.Vector(x * 100, z * 100, y * 100), unreal.Vector(a * 100, c * 100, b * 100)
        rot = unreal.MathLibrary.find_look_at_rotation(eye, at)
        if n == 'Start':
            own(eas.spawn_actor_from_class(unreal.PlayerStart, eye, rot), 'Start', 'Light')
            continue
        cam = own(eas.spawn_actor_from_class(unreal.CameraActor, eye, rot), 'View ' + n, 'Views')
        cam.camera_component.set_field_of_view(75.0)


def level(mesh, axes):
    les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    eas = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    path = ROOT + '/Jongno'
    if EAL.does_asset_exist(path):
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

    def put(name, x, y, z, r, folder, mirror=1):
        a = eas.spawn_actor_from_object(mesh[name], unreal.Vector(x * 100, z * 100, y * 100), unreal.Rotator(roll=0, pitch=0, yaw=-math.degrees(r) + yaw0))
        s = unreal.Vector(size * (mirror if east == 'x' else 1), size * (mirror if east == 'y' else 1), size)
        a.set_actor_scale3d(s)
        return own(a, name, folder)

    def crowd(name, spots, folder, solid=True, dyes=None):
        """many copies of one model in one actor. spots: x, y, z, turn, size, slope east, slope south"""
        # a plain actor: a StaticMeshActor would keep an empty mesh of its own, which the map check warns about
        a = eas.spawn_actor_from_class(unreal.Actor, unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0))
        own(a, name, folder)
        c = copies(a, mesh, name, unreal.ComponentMobility.STATIC, dyes, solid)
        T = []
        for x, y, z, r, s, sx, sz in spots:
            yaw = math.radians(-math.degrees(r) + yaw0)
            rot = unreal.MathLibrary.make_rot_from_zx(unreal.Vector(-sx, -sz, 1), unreal.Vector(math.cos(yaw), math.sin(yaw), 0))
            T.append(unreal.Transform(location=unreal.Vector(x * 100, z * 100, y * 100), rotation=rot, scale=unreal.Vector(size * s, size * s, size * s)))
        c.add_instances(T, False, True)
        if dyes:
            for i, d in enumerate(dyes):
                for k, v in enumerate(d):
                    c.set_custom_data_value(i, k, v, False)
        return a

    for names, x, y, z, r in LAY['sites']:
        for n in names:
            put(n, x, y, z, r, 'Jongno')
    for k, x, y, z, r, m in LAY['houses']:
        put(k, x, y, z, r, 'Houses', m)
    for n in LAY['ground']:
        a = put(n, 0, 0, 0, 0, 'Ground')
        if n.startswith(('U_lit', 'U_pud', 'U_ditch', 'U_water')):
            a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    groups = {}
    for names, x, y, z, r in LAY['stream']:
        for n in names:
            groups.setdefault(('Stream', n), []).append(((x, y, z, r, 1, 0, 0), None))
    for n, x, y, z, r, sx, sz in LAY['things']:
        groups.setdefault(('Market', n), []).append(((x, y, z, r, 1, sx, sz), None))
    for n, x, y, z, r, a, b, t, s, rate, start in LAY['people']:
        groups.setdefault(('People', n), []).append(((x, y, z, r, s, 0, 0), a + b + t + [rate, start]))
    for n, x, y, z, r, s in LAY['green']:
        groups.setdefault(('Plants', n), []).append(((x, y, z, r, s, 0, 0), None))
    for (folder, n), g in sorted(groups.items()):
        solid = folder == 'Stream' or (folder == 'Market' and n[:2] in ('d_', 's_') or n == 'x_brg')
        crowd(n, [q[0] for q in g], folder, solid, [q[1] for q in g] if folder == 'People' else None)

    walkers(eas, own, mesh, axes)
    setting(eas, own, LAY['views'])
    les.save_current_level()


def run():
    names = list(LAY['mesh'])
    with unreal.ScopedSlowTask(len(names) * 2 + 20, 'Building Jongno') as task:
        task.make_dialog(True)
        task.enter_progress_frame(5, 'pictures')
        tex = textures()
        mesh, fresh = meshes(names, task)
        task.enter_progress_frame(5, 'surfaces')
        uv = mesh['marker'].get_static_mesh_description(0)
        # the test box is painted one grey, so its second UV set holds the same number twice unless V was turned over
        v = uv.get_vertex_instance_uv(unreal.VertexInstanceID(0), 1)
        axes = turned(mesh['marker'])
        mats = surfaces(tex, abs(v.x - v.y) > .05, axes)
        for n in fresh:
            task.enter_progress_frame(1, 'finishing ' + n)
            finish(n, mesh[n], mats)
        task.enter_progress_frame(10, 'the street')
        level(mesh, axes)
    for m in (walk_script, crowd_script):
        m.start()
    unreal.log('Hanyang: Jongno is ready')


if __name__ == '__main__':
    run()
