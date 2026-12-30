"""Moves the people and animals that walk through the streets while the level is played. How their arms, legs and clothes move is part of their material (see build_jongno.py); this script takes them along their ways."""
import json, math, os
import unreal

DATA = os.path.join(unreal.SystemLibrary.get_project_directory(), 'Saved', 'hanyang_walk.json')
NEAR, MIDDLE = 4500.0, 10000.0  # centimetres: nearer ones move in every picture, those in the middle in every third, the rest in every eighth
_state = {'handle': None, 'world': None, 'all': [], 'ways': [], 'n': 0}


def ways(source, yaw0):
    """from the page's metres (east, up, south) to Unreal's centimetres. Each point: place, turn, slope along the way"""
    out = []
    for w in source:
        p, n, pts, last = w['p'], len(w['p']), [], None
        for i in range(n):
            a, b = p[i - 1], p[(i + 2) % n]
            dx, dz = b[0] - a[0], b[2] - a[2]
            yaw = -math.degrees(math.atan2(dx, dz)) + yaw0
            if last is not None:  # turns run on past 360, so that nobody spins round between two points
                yaw += 360.0 * round((last - yaw) / 360.0)
            last = yaw
            a, b = p[i - 3], p[(i + 4) % n]
            pts.append([p[i][0] * 100, p[i][2] * 100, p[i][1] * 100, yaw, (b[1] - a[1]) / max(.01, math.hypot(b[0] - a[0], b[2] - a[2])), dx, dz])
        out.append(dict(v=w['v'], l=w['l'], dash=w.get('dash', 0), p=pts))
    return out


def spot(way, who, t):
    """where someone is after t seconds: x, y, z, turn, slope, heading"""
    s, p = who['s'] + way['v'] * t, way['p']
    if way['dash']:  # rats run a little, then stop and look about
        q = s / .8 + who.get('late', 0)
        k = math.floor(q)
        f = min(1.0, (q - k) * 3.0)
        s = (k + f * f * (3 - 2 * f)) * .8
    n = len(p)
    u = (s % way['l']) / way['l'] * n
    i = int(u) % n
    f = u - int(u)
    a, b = p[i], p[(i + 1) % n]
    yaw = b[3] - a[3]
    yaw -= 360.0 * round(yaw / 360.0)
    o = who['off'] * 100 / (math.hypot(a[5], a[6]) or 1.0)  # each keeps a little to one side of the way
    return a[0] + (b[0] - a[0]) * f + a[6] * o, a[1] + (b[1] - a[1]) * f - a[5] * o, a[2] + (b[2] - a[2]) * f, a[3] + yaw * f, a[4] + (b[4] - a[4]) * f, a[5], a[6]


def place(way, who, t):
    x, y, z, yaw, slope, dx, dz = spot(way, who, t)
    if who['beast']:  # four feet follow the slope of the road
        d = math.hypot(dx, dz) or 1.0
        r = math.radians(yaw)
        rot = unreal.MathLibrary.make_rot_from_zx(unreal.Vector(-slope * dx / d, -slope * dz / d, 1), unreal.Vector(math.cos(r), math.sin(r), 0))
    else:
        rot = unreal.Rotator(roll=0, pitch=0, yaw=yaw)
    return unreal.Vector(x, y, z), rot


def _gather(world):
    _state.update(world=world, all=[], n=0)
    if not os.path.exists(DATA):
        return
    with open(DATA) as f:
        d = json.load(f)
    _state['ways'] = d['ways']
    for a in unreal.GameplayStatics.get_all_actors_with_tag(world, 'walk'):
        i = next((int(str(t)[1:]) for t in a.get_editor_property('tags') if str(t)[:1] == 'w' and str(t)[1:].isdigit()), None)
        if i is not None and i < len(d['walkers']):
            who = d['walkers'][i]
            x, y = spot(d['ways'][who['way']], who, 0.0)[:2]
            _state['all'].append([a, d['ways'][who['way']], who, x, y])
    unreal.log('Hanyang: %d people and animals are walking' % len(_state['all']))


def _tick(dt):
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
    if not world:
        if _state['world']:
            _state.update(world=None, all=[])
        return
    if world != _state['world']:
        _gather(world)
    if not _state['all']:
        return
    pc = unreal.GameplayStatics.get_player_controller(world, 0)
    pawn = pc.get_controlled_pawn() if pc else None
    at = pawn.get_actor_location() if pawn else unreal.Vector(0, 0, 0)
    cx, cy, t = at.x, at.y, unreal.GameplayStatics.get_time_seconds(world)
    _state['n'] = n = _state['n'] + 1
    for j, m in enumerate(_state['all']):
        d = max(abs(m[3] - cx), abs(m[4] - cy))
        if d > NEAR and (n + j) % (3 if d < MIDDLE else 8):
            continue
        loc, rot = place(m[1], m[2], t)
        m[3], m[4] = loc.x, loc.y
        m[0].set_actor_location_and_rotation(loc, rot, False, True)


def _safe(dt):
    try:
        _tick(dt)
    except Exception as e:
        stop()
        unreal.log_error('Hanyang: the walkers stopped: %s' % e)


def start():
    stop()
    _state['handle'] = unreal.register_slate_post_tick_callback(_safe)


def stop():
    if _state['handle']:
        unreal.unregister_slate_post_tick_callback(_state['handle'])
        _state['handle'] = None
    _state.update(world=None, all=[])
