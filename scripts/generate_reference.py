#!/usr/bin/env python3
"""Build the generic reference from a pinned dexstation commit using the stdlib."""

import argparse
import ast
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/reference"
REVISION = "391277ba2683a3aa82a269e35a658d1eeefe1d81"
SCHEMAS = "src/dexstation/contracts/schemas/"
WEB = "src/dexstation/server/web/"

# Exclude the task-specific vocabulary from the upstream contract projection.
OUT_OF_SCOPE = re.compile(r"game[p]ad|auto[p]ilot|\bq[t]e\b", re.I)
SITE_OMISSIONS = {"operator.cap_letters", "camera.serials", "camera.camera_3"}
DESCRIPTIONS = {
    ("camera", "real"): "Physical camera binding and calibration references.",
    ("site", "simulation.resources"): "Optional resource root for task assets. Leave empty to use the workspace.",
    ("task", "recording"): "Use `format` alone for the global recorder. To select streams, set `mode` and include `format` if the task owns a layer format.",
    ("task", "recording.format"): "Task layer format identifier. Required when `mode` is omitted.",
    ("task", "recording.mode"): "Use `extend` to keep the global recording or `replace` to keep episode metadata and clock rows with the selected streams.",
    ("task", "recording.topics[].topic"): "Platform topic name or shell-style pattern.",
    ("task", "recording.topics[].encoder"): "Registered encoder name or `module:Factory`.",
    ("task", "recording.topics[].options"): "Encoder-specific options.",
    ("task", "recording.cameras[].name"): "Declared camera name for the active mode.",
    ("task", "recording.cameras[].fps"): "Archive frames per second. The real camera archive supports up to 30.",
    ("task", "recording.ros2[].topic"): "External ROS2 topic name.",
    ("task", "recording.ros2[].type"): "Installed ROS2 message type, such as `std_msgs/msg/String`.",
    ("task", "recording.ros2[].encoder"): "Registered encoder name or `module:Factory`.",
}

# Read and write shapes come from server/app.py and server/handlers/.
HTTP = {
    "/": ("", "Console HTML and browser session cookie."),
    "/aux-video": ("Query: optional `stream`.", "WebSocket allocation messages or binary frames for an allocated stream."),
    "/video": ("", "Main simulation WebSocket video stream."),
    "/concept": ("Filename below this prefix.", "Console artwork and related assets."),
    "/overlay": ("Filename below this prefix.", "Console styles, fonts, and presentation modules."),
    "/tools": ("Filename below this prefix.", "Shared web tool module."),
    "/web": ("Filename below this prefix.", "Renderer web assets."),
    "/concept/twin-camera_3.png": ("", "Main twin still. Legacy path for the same resource as the twin still API."),
    "/tasks/{task_id}/web/{file}": ("Path: `task_id`, `file`.", "File relative to the registered task's web directory."),
    "/action": ("`action` (string), optional `params` (object).", "Receipt from the active mode. Actions include a task action ID, `part.set` with `part` and `on`, `twin.set` with `on`, and `camera.set` with `usb_port` and `on` when the mode offers them."),
    "/arms/init": ("Optional `side` (`left` or `right`), optional `session` (session settings for idle start).", "202 with `session_id` and state. Queue the forward initialization of the selected arm or both arms."),
    "/hands/init": ("Optional `side` (`left` or `right`), optional `session` (session settings for idle start).", "202 with `session_id` and state. Queue opening the selected hand or both hands."),
    "/camera/{action}": ("Path: `start`, `stop`, `snapshot`, `record/start`, or `record/stop`. For `snapshot`: optional query `camera_name` and body `label`.", "Camera operation result. Snapshot returns the saved PNG name and same-frame metadata when using a bound real camera."),
    "/camera/status": ("Query: optional `camera_name`.", "Camera state, devices, and quality data."),
    "/camera/preview.jpg": ("Query: optional `camera_name`.", "Fresh JPEG preview."),
    "/camera/still.jpg": ("Query: `camera_name`.", "Last saved still for a stopped real view."),
    "/camera/photos": ("Query: optional `camera_name`.", "Saved calibration photo list."),
    "/camera/photos/{name}": ("Path: `name`. Query: optional `camera_name`.", "Original saved photo or its metadata file."),
    "/camera/record/state": ("", "RGB-D recording state and quality report."),
    "/cameras": ("", "Camera inventory with `declared`, connected `cameras`, and `disconnected` entries."),
    "/cameras/main": ("`usb_port` (bound port or null).", "Camera inventory after assigning or clearing the main view."),
    "/cameras/aux": ("`usb_port` (bound port), `add` (boolean).", "Camera inventory after adding or removing an auxiliary view."),
    "/can/bring-up": ("`role: linkerta`, optional `password` for the installed helper.", "CAN readiness result. HTTP 409 on a failed bring-up."),
    "/config": ("", "Configuration catalog, capabilities, effective defaults, and current `state`."),
    "/episodes": ("Query: optional `task`.", "Array of episode summaries including IDs, notes, cameras, and integrity."),
    "/episodes/{id}": ("Path: `id`.", "Episode `id`, `meta`, `integrity`, and `voided`, plus state."),
    "/episodes/{id}/video/{camera}": ("Path: `id`, `camera`.", "Download the declared episode camera MP4."),
    "/episodes/{id}/export": ("Path: `id`.", "Export result including `output` for an eligible episode."),
    "/episodes/{id}/void": ("Path: `id`. Body: optional `reason`.", "Mark the episode void and return the result with state."),
    "/events": ("", "Server-Sent Events with full status snapshots."),
    "/glove-overlay": ("`layers` with booleans `enabled`, `A`, and `C`.", "Current state after updating overlay visibility."),
    "/glove-recording": ("Optional `hand` (`left` or `right`) and `label`.", "Start guided glove capture and return its status."),
    "/glove-recording/cancel": ("", "Cancel guided capture and return its status."),
    "/mode/switch": ("`mode` (registered mode ID).", "State after activating the requested mode."),
    "/notes": ("`text` (string).", "Current state after appending the note."),
    "/real/arm-joints": ("", "Cached joints, keyed by arm, with sample timing."),
    "/real/arm-joints/acquire": ("", "Fresh joints from the real-mode observer while idle. Includes `arms.<part>.q_rad`."),
    "/real/estop": ("Optional `clicked_wall_ms`.", "Real stop report with the arm power-off request and hand output latch result."),
    "/real/halt": ("Optional `clicked_wall_ms`.", "Real stop report with the arm hold request and hand output latch result."),
    "/recording/start": ("Optional `note` and `force` (boolean, default false).", "Start recording and return `episode_id` with state. Use force only with operator authorization."),
    "/recording/stop": ("", "Return `episode_id` and state while saving and integrity checking proceed."),
    "/remote-control": ("`enabled` (boolean), local browser session required.", "Current state after updating remote write permission."),
    "/retarget/switch": ("`method` from `config.retarget_methods`.", "State after switching the running ROS2 retarget process."),
    "/rollouts/execute": ("`certificate_id`, optional `recording: {cameras: [...]}`.", "202 with `session_id`, `certificate_id`, and `status: arming` in Real robot."),
    "/rollouts/preflight": ("`rollout`, `start_pose_rad`, optional `task` and `seed`.", "202 with `preflight_id`, status, and progress counters."),
    "/rollouts/preflight/{id}": ("Path: `id`.", "Job status and progress. A certified job includes `certificate`, `warnings`, and `facing`. A failed job includes `error`."),
    "/rollouts/preview": ("`certificate_id`.", "202 with `session_id`, `certificate_id`, and `status: starting` in Simulation."),
    "/session/start": ("Session options in the table below.", "Current state after accepting a session start."),
    "/session/stop": ("", "Current state after stopping the session and its owned resources."),
    "/signal-source/switch": ("`source` (`teleop` or `real_robot`).", "State after switching the live signal source when supported."),
    "/snapshot": ("Optional `delay_s` (0–3600) and `label` (up to 120 characters).", "Scheduled snapshot with job ID."),
    "/snapshot/cancel": ("", "Snapshot job status after canceling a pending countdown."),
    "/snapshots": ("", "Published snapshots with names, metadata, and available files."),
    "/snapshots/{name}": ("Path: `name` or `name/file`.", "Snapshot metadata or an individual PNG/JSON file."),
    "/status": ("", "Full status snapshot including session, recording, parts, stream, disk, and recent control events."),
    "/task/action": ("`action` (string), optional `params` (object).", "Task action receipt. 409 if the action forbids use during recording."),
    "/tasks/{task_id}/cells": ("Path: `task_id`. Query: optional `workbench` ID.", "`cells`, `panes`, and `actions`, with served module and CSS paths."),
    "/topics": ("", "`topics` array with `name`, `last_stamp`, and `rate_hz` for the active session. Empty when no session is running."),
    "/topics/{name}": ("Path parameter `name` is the topic name. URL-encode it.", "Latest `name`, `stamp`, and `value`. HTTP 404 when no sample exists and HTTP 422 when the value is unavailable."),
    "/twin/still.png": ("Query: optional `camera`, `workbench`, `task`, and `scene`.", "PNG still for the selected twin scene."),
    "/view": ("`view` (primary camera name).", "Current state after selecting the main camera."),
}

# The MCP registry provides the tool contract. The adapter methods provide
# the result shapes below, including the ordered image blocks.
MCP_OUTPUT = {
    "list_capabilities": "Array of declarations with `name`, `modes`, `effect`, and `purpose`.",
    "status": "Status summary object, or the requested subset of raw keys.",
    "config": "Full configuration response or the selected top-level section.",
    "start_sim_session": "Session start response with `state` and `safety`.",
    "stop_session": "Session stop response with `state` and `safety`.",
    "rollout_preflight": "Job object with progress and the certificate or failure when available.",
    "rollout_preview": "Simulation session receipt with `session_id`, `certificate_id`, and `status`.",
    "rollout_execute": "Real execution receipt with `session_id`, `certificate_id`, and `status`.",
    "measured_arm_joints": "Cached arm joint and timing object from the real service.",
    "stop_real_session": "Real session stop response with `state` and `safety`.",
    "list_topics": "`topics` array with `name`, `last_stamp`, and `rate_hz` for the active session.",
    "read_topic": "Latest `name`, `stamp`, and `value` for the requested topic. Returns an error when no sample exists.",
    "list_cameras": "Camera inventory object, including declared and bound cameras.",
    "camera_start": "Action receipt. Read status for camera readiness.",
    "camera_snapshot": "Same-frame metadata in a JSON text block, then the saved PNG as an image block.",
    "camera_frame": "Source and selection metadata, then a JPEG preview or saved PNG image block.",
    "sim_snapshot": "JSON with `snapshot` and ordered `image_files`, then one image block for each file.",
    "list_snapshots": "Array of saved snapshot entries and metadata.",
    "list_camera_photos": "Array of saved calibration photo entries.",
    "recent_events": "Array of matching recent control events.",
}


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |",
             "| " + " | ".join("---" for _ in headers) + " |"]
    for row in rows:
        cells = [str(cell).replace("|", r"\|").replace("\n", " ") for cell in row]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def code(value):
    return f"`{value}`"


def literal(value):
    return code(json.dumps(value, ensure_ascii=False, separators=(", ", ": ")))


def allowed(value):
    return not OUT_OF_SCOPE.search(str(value))


def field_type(spec):
    if isinstance(spec, bool):
        return "any" if spec else "forbidden"
    if "$ref" in spec:
        return code(spec["$ref"].rsplit("/", 1)[-1].removesuffix(".schema.json"))
    if "const" in spec:
        return literal(spec["const"]) if allowed(spec["const"]) else ""
    if "enum" in spec:
        return ", ".join(map(literal, filter(allowed, spec["enum"])))
    sides = spec.get("anyOf", spec.get("oneOf", []))
    if sides:
        return " or ".join(dict.fromkeys(kind for side in sides if (kind := field_type(side))))
    types = spec.get("type", "any")
    if types == "array" and isinstance(spec.get("items"), dict):
        item_type = field_type(spec["items"])
        return "array of " + item_type if item_type else "array"
    return " or ".join(types) if isinstance(types, list) else types


def constraints(spec, *, defaults=True):
    result = []
    for key, label in [
        ("minimum", "minimum"), ("maximum", "maximum"),
        ("exclusiveMinimum", "greater than"), ("exclusiveMaximum", "less than"),
        ("minItems", "fewest items"), ("maxItems", "most items"),
        ("minLength", "minimum length"), ("maxLength", "maximum length"),
        ("pattern", "pattern"), ("default", "default"), ("format", "format"),
    ]:
        if key in spec and allowed(spec[key]) and (key != "default" or defaults):
            result.append(f"{label} {literal(spec[key])}")
    if spec.get("uniqueItems"):
        result.append("unique items")
    if spec.get("deprecated"):
        result.append("deprecated")
    alternatives = spec.get("oneOf", [])
    if alternatives and all("required" in side for side in alternatives):
        groups = [", ".join(map(code, side["required"])) for side in alternatives
                  if all(map(allowed, side["required"]))]
        if groups:
            result.append("one of " + " or ".join(groups))
    return ", ".join(result)


def schema_rows(spec, schema_name, prefix=""):
    result = []

    def add(path, child, required):
        if not allowed(path) or path in SITE_OMISSIONS:
            return
        if isinstance(child, bool):
            result.append((code(path), field_type(child), "—", "", ""))
            return
        if "const" in child and not allowed(child["const"]):
            return
        if schema_name == "task" and path == "recording":
            # The descriptions explain both variants without repeating fields.
            child = {key: value for key, value in child.items() if key != "oneOf"}
        description = DESCRIPTIONS.get((schema_name, path), child.get("description", ""))
        if schema_name == "site" and (child.get("deprecated") and "serial" in description.lower()):
            return
        if schema_name == "site" and path.startswith("camera.usb_ports."):
            description = "Host USB port path. Use the USB device component shown under /sys/bus/usb/devices."
        if child.get("deprecated"):
            description = "Legacy compatibility field."
        description = re.sub(r"; ([a-z])", lambda match: ". " + match[1].upper(), description)
        if description:
            description = description[0].upper() + description[1:]
        result.append((code(path), field_type(child),
                       "yes" if required else "—", constraints(child, defaults=schema_name != "site"),
                       " ".join(description.split()) if allowed(description) else ""))
        result.extend(schema_rows(child, schema_name, path))

    for key, child in spec.get("properties", {}).items():
        add(f"{prefix}.{key}" if prefix else key, child, key in spec.get("required", []))
    items = spec.get("items")
    if isinstance(items, dict):
        result.extend(schema_rows(items, schema_name, prefix + "[]"))
    for pattern, child in spec.get("patternProperties", {}).items():
        add(f"{prefix}.<key>", dict(child, pattern=pattern), False)
    extra = spec.get("additionalProperties")
    if isinstance(extra, dict):
        add(f"{prefix}.<key>", extra, False)
    for branch in ("allOf", "anyOf", "oneOf"):
        for child in spec.get(branch, []):
            relevant = all(isinstance(rule, bool) or allowed(rule.get("const", "")) for rule in child.get("properties", {}).values())
            if relevant:
                result.extend(schema_rows(child, schema_name, prefix))
    return list(dict.fromkeys(result))


def schemas(read_json):
    headers = ["Field", "Type or values", "Required", "Constraints", "Description"]
    for name in ("site", "task", "workbench", "camera"):
        schema = read_json(SCHEMAS + name + ".schema.json")
        sections = [table(headers, schema_rows(schema, name))]
        for label, definition in schema.get("$defs", {}).items():
            rows = schema_rows(definition, name)
            if rows:
                sections.extend([f"### {label}", table(headers, rows)])
        write(ASSETS / f"{name}-fields.md", "\n\n".join(sections))


def routes(read, read_json):
    routes = {}
    for method, path in read_json("tests/fixtures/golden/routes.json"):
        routes.setdefault(path, []).append(method)
    rows = []
    annotated = set()
    for path, methods in sorted(routes.items()):
        prefix = "/api/v1"
        key = path.removeprefix(prefix)
        if key.endswith(".mjs"):
            fields, output = "", "Console JavaScript module."
        else:
            fields, output = HTTP[key]
            annotated.add(key)
        display = f"{path}/{{filename}}" if key in {"/concept", "/overlay", "/tools", "/web"} else path
        rows.append((", ".join(methods), code(display), fields or "—", output))
    if annotated != HTTP.keys():
        raise ValueError(f"Stale HTTP route descriptions: {HTTP.keys() - annotated}")
    app = read("src/dexstation/server/app.py")
    for path in ("/camera/{action:", "/tasks/{task_id}/web/{file:", "/snapshots/{name:"):
        if path not in app:
            raise ValueError(f"Route pattern changed: {path}")
    write(ASSETS / "http-routes.md", table(["Method", "Route", "Input", "Result"], rows))


def mcp(read):
    module = ast.parse(read("src/dexstation/mcp/server.py"))
    assignments = {
        target.id: node.value for node in module.body if isinstance(node, ast.Assign)
        for target in node.targets if isinstance(target, ast.Name)
    }
    names = {key: ast.literal_eval(assignments[key]) for key in ("BOTH", "REAL_ROBOT", "SIMULATION")}

    def evaluate(value):
        if isinstance(value, ast.Name):
            return names[value.id]
        if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == "dict":
            return {kw.arg: evaluate(kw.value) for kw in value.keywords}
        return ast.literal_eval(value)

    names["STRINGS"] = evaluate(assignments["STRINGS"])
    rows = []
    for element in assignments["TOOLS"].elts:
        if element.func.id != "ToolDeclaration" or element.keywords:
            raise ValueError("MCP declaration format changed")
        name, modes, effect, _purpose, properties, *required = map(evaluate, element.args)
        required = required[0] if required else ()
        inputs = []
        for field, spec in properties.items():
            if not allowed(field):
                continue
            parts = [field_type(spec), constraints(spec), "required" if field in required else "optional"]
            inputs.append(f"{code(field)} ({', '.join(filter(None, parts))})")
        modes = "Both" if modes == names["BOTH"] else code(modes[0])
        rows.append((code(name), modes, code(effect), " · ".join(inputs) or "—", MCP_OUTPUT[name]))
    if {r[0].strip("`") for r in rows} != MCP_OUTPUT.keys():
        raise ValueError("MCP tool result descriptions need updating")
    write(ASSETS / "mcp-tools.md", table(["Tool", "Mode", "Effect", "Inputs", "Result"], rows))


def save_svg(name, body, *, view_box="0 0 24 24"):
    # The console sets these paint attributes in its shared stylesheet.
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view_box}" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
    write(ROOT / "static/icons" / f"{name}.svg", svg)


def icons(read):
    html = read(WEB + "index.html")
    controls = {
        "Start session": "start-session", "Stop session": "stop-session", "Sound": "sound",
        "Record (R)": "record", "Stop recording (S)": "stop-recording",
        "Add note (N focuses note)": "add-note", "Glove overlay": "glove-overlay",
        "Glove skeleton · tubes": "glove-skeleton", "Dexhand · joint rings": "joint-rings",
        "Snapshot": "snapshot", "Saved snapshots": "saved-snapshots",
        "Glove recording": "glove-recording", "Camera": "camera", "Events / episodes": "events-episodes",
    }
    for label, name in controls.items():
        match = re.search(r'<(?:button|summary)\b[^>]*aria-label="' + re.escape(label)
                          + r'"[^>]*>\s*<svg[^>]*>(.*?)</svg>', html, re.S)
        body = match.group(1)
        if name == "sound":
            body, muted = (re.sub(r'<path class="sound-' + variant + r'"[^>]*/>', "", body)
                           for variant in ("off", "on"))
            save_svg("sound-muted", muted)
        save_svg(name, body)
    auxiliary = read(WEB + "auxiliary-panel.mjs")
    for name, pattern in {
        "cameras-only": r"'camera-only-toggle','([^']+)'",
        "pin": r"'pane-pin','([^']+)'",
        "enlarge": r"enlarge:'([^']+)'",
        "restore": r"restore:'([^']+)'",
    }.items():
        save_svg(name, f'<path d="{re.search(pattern, auxiliary).group(1)}"/>')
    save_svg("table-top", re.search(r"id==='table'\)svg.innerHTML='([^']+)'", auxiliary).group(1))
    camera_rect = re.search(r"svg.innerHTML='(<rect[^']+)'", auxiliary).group(1)
    save_svg(
        "camera-view",
        camera_rect
        + '<text x="12" y="16" text-anchor="middle" fill="currentColor" stroke="none" font-size="11">CA</text>',
    )
    panel = read(WEB + "concept/panel.mjs")
    home, left, right = (re.search(r"const " + part + r" = '([^']+)'", panel).group(1)
                         for part in ("HOME", "LEFT_PAREN", "RIGHT_PAREN"))
    save_svg("init-both", left + home + right)
    save_svg("init-left", f'<g transform="translate(2)">{left}{home}</g>')
    save_svg("init-right", f'<g transform="translate(-2)">{home}{right}</g>')


def samples(read_json):
    workbench = read_json("src/dexstation/examples/ar5_g20/data/ar5_08_g20_bench_bimanual.workbench.json")
    tasks = "src/dexstation/task_plugins/"
    cube = read_json(tasks + "tabletop_cube_grasp/data/task.json")["objects"][0]
    table_camera = read_json(tasks + "empty/data/task.json")["auxiliary_cameras"][0]
    rollout = read_json("src/dexstation/contracts/examples/rollout.json")
    for file, payload in (("ar5-g20-declaration", workbench), ("cube-object", cube),
                          ("empty-table-camera", table_camera), ("rollout", rollout)):
        write(ASSETS / f"{file}.json", json.dumps(payload, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()

    def read(path):
        return subprocess.check_output(
            ["git", "-C", str(args.checkout), "show", f"{REVISION}:{path}"], encoding="utf-8"
        )

    def read_json(path):
        return json.loads(read(path))

    routes(read, read_json)
    schemas(read_json)
    mcp(read)
    icons(read)
    samples(read_json)


if __name__ == "__main__":
    main()
