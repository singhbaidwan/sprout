"""Stateless JSON game operations shared by the local server and browser worker."""

import json
from pathlib import Path

from .engine import CROPS, MISSIONS, GameError, new_state
from .interpreter import run_script
from .continuous import step_script
from .team import step_team
from .saves import validate_save
from . import cultivation, challenges, efficiency, recycling, layout, conveyors, stock_policy, bread_routing
from .world import create_game, validate_game
from .factory import CATALOG, MISSIONS as FACTORY_MISSIONS, new_factory, Factory

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"
MAX_BODY = 100000
MAX_SAVE_BODY = 1000000
MAX_CONTROLLER_BODY = 600000


def body_size_error(path, length):
    if path == "/api/save/validate":
        limit = MAX_SAVE_BODY
    elif path in ("/api/controller/step", "/api/team/step"):
        limit = MAX_CONTROLLER_BODY
    else:
        limit = MAX_BODY
    if not 0 < length <= limit:
        return {"error": f"Request must be between 1 and {limit:,} bytes."}
    return None


def bootstrap():
    care = ("crop_care", "irrigation")
    classic = ("starter", "full_field", "smart_farmer", "carrots", "continuous", *care)
    factory = ("starter", "harvest", "bakery", "orders", "continuous", "team_farmer", "team_courier",
               "recycling", "recycling_loop", "layout_lab", "conveyors", "conveyor_loop",
               "target_demo", "target_farmer", "branch_demo", "branch_farmer")
    examples = {name: (EXAMPLES / f"{name}.py").read_text(encoding="utf-8") for name in classic}
    factory_examples = {
        name: (EXAMPLES / f"factory_{name}.py").read_text(encoding="utf-8") for name in factory
    }
    factory_examples.update({name: examples[name] for name in care})
    return {
        "state": new_state(), "crops": CROPS, "missions": MISSIONS, "examples": examples,
        "challenges": challenges.CATALOG, "cultivation": cultivation.RULES,
        "chapters": {
            "classic": {"title": "Home farm", "state": new_state(), "missions": MISSIONS, "examples": examples},
            "factory": {"title": "The Breadworks", "state": new_factory(), "missions": FACTORY_MISSIONS,
                        "examples": factory_examples, "catalog": CATALOG},
        },
    }


def post(path, body):
    size_error = body_size_error(path, len(body))
    if size_error:
        return 413, size_error
    try:
        payload = json.loads(body)
        if not isinstance(payload, dict):
            raise GameError("Expected a JSON object.")
        return _dispatch(path, payload)
    except (ValueError, TypeError, UnicodeDecodeError, RecursionError) as exc:
        return 400, {"error": str(exc)[:300]}


def _dispatch(path, payload):
    if path == "/api/save/validate":
        return 200, {"save": validate_save(payload.get("save"))}
    if path == '/api/challenge/start':
        state = challenges.start(payload.get('id'), payload.get('drones'))
        roles = ('farmer', 'courier') if payload['drones'] == 2 else ('solo', 'courier')
        codes = [(EXAMPLES / f'challenge_{role}.py').read_text(encoding="utf-8") for role in roles]
        return 200, {'state': state, 'codes': codes}
    if path == '/api/efficiency/reset':
        state = validate_game(payload.get('state'))
        if state.get('scenario') != 'factory' or 'challenge' in state:
            raise GameError('Reset measurements in your Breadworks campaign between programs.')
        state['efficiency'] = efficiency.new_window(state)
        return 200, {'state': state, 'message': 'Efficiency measurement window restarted.'}
    if path == "/api/validate":
        return 200, {"state": validate_game(payload.get("state"))}
    if path == "/api/controller/step":
        state = validate_game(payload.get("state"))
        return 200, step_script(payload.get("code"), state, payload.get("checkpoint"))
    if path == "/api/team/step":
        state = validate_game(payload.get("state"))
        return 200, step_team(payload.get("codes"), state, payload.get("checkpoint"))
    if path == "/api/run":
        state = validate_game(payload.get("state"))
        return 200, run_script(payload.get("code"), state)
    if path == "/api/unlock":
        farm = create_game(validate_game(payload.get("state")))
        message = farm.unlock(payload.get("item"))
        return 200, {"state": farm.snapshot(), "message": message}
    if path == '/api/recycling':
        state = validate_game(payload.get('state'))
        message = recycling.configure(state, payload.get('enabled'))
        return 200, {'state': state, 'message': message}
    if path == '/api/layout':
        state = validate_game(payload.get('state'))
        message = layout.configure(state, payload.get('positions'))
        return 200, {'state': state, 'message': message}
    if path == '/api/conveyors':
        state = validate_game(payload.get('state'))
        message = conveyors.configure(state, payload.get('enabled'), payload.get('routes'))
        return 200, {'state': state, 'message': message}
    if path == '/api/conveyor/policies':
        state = validate_game(payload.get('state'))
        message = stock_policy.configure(state, payload.get('policies'))
        return 200, {'state': state, 'message': message}
    if path == '/api/conveyor/routing':
        state = validate_game(payload.get('state'))
        message = bread_routing.configure(state, payload.get('mode'))
        return 200, {'state': state, 'message': message}
    if path == "/api/settings":
        state = validate_game(payload.get("state"))
        if 'challenge' in state:
            raise GameError('Growing options are fixed for this challenge. Return to your farm to change them.')
        message = cultivation.configure(state, payload.get("settings"))
        return 200, {"state": state, "message": message}
    if path == "/api/order":
        farm = create_game(validate_game(payload.get("state")))
        if not isinstance(farm, Factory):
            raise GameError("Delivery orders belong to the Breadworks chapter.")
        message = farm.start_order()
        return 200, {"state": farm.snapshot(), "message": message}
    return 404, {"error": "Not found."}


def browser_request(path, body):
    """Return one JSON response to the worker's fixed Python entry point."""
    if body is None:
        result = (200, bootstrap()) if path == "/api/bootstrap" else (404, {"error": "Not found."})
    else:
        result = post(path, body.encode("utf-8"))
    return json.dumps(result, allow_nan=False)
