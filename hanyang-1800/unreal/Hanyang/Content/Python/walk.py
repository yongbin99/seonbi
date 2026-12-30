"""Keeps the player on the ground at eye height while the level is played. Press Play, then W A S D and the mouse; Shift walks faster, F rises above the roofs, G comes down again."""
import unreal

EYE = 160.0     # centimetres above the ground
WALK, RUN = 190.0, 620.0
_state = {'handle': None, 'fly': False, 'z': None}


def _down(pc, name):
    key = unreal.Key()
    key.import_text(name)
    return pc.is_input_key_down(key)


def _tick(dt):
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
    if not world:
        _state.update(fly=False, z=None)
        return
    pc = unreal.GameplayStatics.get_player_controller(world, 0)
    pawn = pc.get_controlled_pawn() if pc else None
    if not pawn:
        return
    if _down(pc, 'F'):
        _state['fly'] = True
    if _down(pc, 'G'):
        _state.update(fly=False, z=None)
    move = pawn.get_component_by_class(unreal.FloatingPawnMovement)
    if move:
        top = (3000.0 if _state['fly'] else RUN) if _down(pc, 'LeftShift') else (900.0 if _state['fly'] else WALK)
        move.set_editor_property('max_speed', top)
        move.set_editor_property('acceleration', top * 5)
        move.set_editor_property('deceleration', top * 8)
    if _state['fly']:
        if _down(pc, 'F'):  # rises for as long as F is held
            pawn.add_movement_input(unreal.Vector(0, 0, 1), 1.0)
        return
    p = pawn.get_actor_location()
    first = _state['z'] is None
    # look for the ground from hip height, so that tables and roofs are not climbed; the first time from where the player is
    start, end = unreal.Vector(p.x, p.y, p.z - (0 if first else 90)), unreal.Vector(p.x, p.y, p.z - (20000 if first else 600))
    hit = unreal.SystemLibrary.line_trace_single(world, start, end, unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [pawn], unreal.DrawDebugTrace.NONE, True)
    if not hit:
        return
    goal = hit.to_tuple()[5].z + EYE
    z = goal if first else p.z + (goal - p.z) * min(1.0, dt * 10)
    _state['z'] = z
    pawn.set_actor_location(unreal.Vector(p.x, p.y, z), False, True)


def _safe(dt):
    try:
        _tick(dt)
    except Exception as e:
        stop()
        unreal.log_error('Hanyang: walking stopped: %s' % e)


def start():
    stop()
    _state['handle'] = unreal.register_slate_post_tick_callback(_safe)


def stop():
    if _state['handle']:
        unreal.unregister_slate_post_tick_callback(_state['handle'])
        _state['handle'] = None
