---
title: Write a task plugin
weight: 60
---

# Write a task plugin

A task plugin packages a task profile, Python hooks, and optional browser views. This example adds a height display to a copy of **Tabletop cube grasp**.

## Install the task

1. Put the profile in `src/cube_lab/data/task.json`, with `id` set to `cube_lab`. Create `src/cube_lab/__init__.py` and `src/cube_lab/web/height.mjs`. Create this `pyproject.toml` at the project root.

   ```toml
   [build-system]
   requires = ["setuptools>=77"]
   build-backend = "setuptools.build_meta"

   [project]
   name = "dexstation-cube-lab"
   version = "0.1.0"
   requires-python = ">=3.10"
   dependencies = ["dexstation"]

   [project.entry-points."dexstation.tasks"]
   cube_lab = "cube_lab:entry"

   [tool.setuptools.packages.find]
   where = ["src"]

   [tool.setuptools.package-data]
   cube_lab = ["data/*.json", "web/*.mjs"]
   ```

2. Export a `TaskPlugin` entry. Keep device connections, subprocesses, and threads out of module imports.

   ```python
   from pathlib import Path

   from dexstation.api import TaskPlugin

   API_VERSION = 1
   ROOT = Path(__file__).parent
   entry = TaskPlugin("cube_lab", __name__, ROOT / "data", ROOT / "web")
   ```

3. Add a cell to the task's `cells` array.

   ```json
   {"id": "height_display", "title": "Cube height", "module": "web/height.mjs"}
   ```

   Use a module pane in `panes` to show the same display in the grid. For a grid module, `api.layout.enlarged` and `api.layout.subscribe(callback)` are available to adapt the layout.
4. In `height.mjs`, export `mount(root, api)`. The subscription receives live `status.task`. Export an optional `unmount()` for the resources you own. The shell handles its own status subscriptions.

   ```js
   export function mount(root, api) {
     const height = root.ownerDocument.createElement('p');
     root.append(height);
     api.subscribe(task => {
       const z = task?.channels?.cube_pose?.[2];
       height.textContent = Number.isFinite(z) ? `${z.toFixed(3)} m` : 'Waiting for cube pose';
     });
   }
   ```

5. From the package root, run `python -m pip install .` in the interpreter environment used by dexstation. Run `dexstation task validate cube_lab --json` and restart the server. The task appears in `GET /api/v1/config`, `GET /api/v1/tasks/cube_lab/cells` resolves the module URL, and the cell shows the current height during a simulation.

## Add hooks and controls

| Need | Interface |
| --- | --- |
| Publish derived values | Export `cell_state(task_status)` from the task package. Return JSON keyed by cell ID, then read it from `task.cell_state` in the browser. |
| Handle a task action | Declare the action in `task.json` and export its callable through `ACTIONS` or a named package attribute. The callback takes `(ActionContext, params)`. Use the cell's `api.action(name, params)` to request it. |
| Read or act on the active mode | Use `api.status()` and `api.action(name, params)`. Use capability keys to decide which controls to show. |
| Extend the session form | Use `api.addSessionControl(node)` to mount a node and `api.sessionOptions(read)` to supply an object for the start request. Use the schema's `session_options` for ordinary typed fields. |
| Reconstruct task display during replay | Export `replay_reset(context)` and `replay_event(context, event, sim_time_s)`. Events arrive in journal order at the corresponding simulation boundary. |
| Register custom object or channel types | Register them from the entry's `activate` hook, before the selected task profile is validated. |

## Reuse a web or Python tool

- **Web tools.** Within dexstation, put a shared drawing module in `src/dexstation/web_tools/<tool>/index.mjs`. Its public entry is `/tools/<tool>/index.mjs`. Pass a DOM node and plain data. Let the calling cell subscribe to state and translate it into the drawing data. For a single task package, serve its helper beside the cell and import it by relative path.
- **Python tools.** Put a reusable offline helper in a package such as the platform's `src/dexstation/tools/eye_to_hand/`. Give it plain inputs, model or control data, and output paths. Call it directly from the task code. Keep device and HTTP calls in the calling service. For example, the eye-to-hand planning tool takes a composed scene, camera intrinsics and poses, marker geometry, and resolved limits.

## Add an input source

1. Implement `poll(now)`, `drain_events()`, `boundary()`, and `close()`. The source exposes `health.snapshot()`, `decode_errors`, and `received_packets`. Use the input contract's command and event values.
2. Wrap its factory in `SourceEntry`. The factory gets a `SourceContext` containing accepted options, scene, mapper, motion profile, and initial state. Choose a clock and declare supported `modes`, such as `modes=("simulation",)`. A bench-dependent source can declare `requires={"workbench": ["ar5_08_g20_bench_bimanual"]}`.
3. Use a `dexstation.sources` entry point for a standalone source. For a task-owned source, include the entry in `TaskPlugin.sources`, set `SourceCapabilities(task_declared=True)` when the source depends on the task declaration, and add that source's `id` and package `module` to the task's `sources` list. Point the `SourceEntry` factory at your module's `make_source(context)`.
4. Restart and check `GET /api/v1/config`. The source is registered, and the console offers it for its declared mode and eligible bench. Select it for a simulation, then inspect input health and confirm that stopping the session closes the source. Discovery errors appear under `plugin_status.errors`.

### Example source for an idle simulation

Add this file as `src/cube_lab/idle.py`. It supplies an empty command stream so you can check discovery and lifecycle before implementing a device reader.

```python
from dexstation.api import InputHealth, SourceCapabilities, SourceEntry


class IdleInput:
    def __init__(self):
        self.health = InputHealth()
        self.decode_errors = 0
        self.received_packets = 0

    def poll(self, now):
        return []

    def drain_events(self):
        return []

    def boundary(self):
        return [], self.received_packets

    def close(self):
        pass


def make_source(context):
    return IdleInput()


source_entry = SourceEntry(
    "cube_idle", make_source, SourceCapabilities(clock="simulation"),
    modes=("simulation",),
)
```

Register it in `pyproject.toml`, reinstall the package, and restart the service.

```toml
[project.entry-points."dexstation.sources"]
cube_idle = "cube_lab.idle:source_entry"
```

The **Input** menu in Simulation lists `cube_idle`. The scene remains at rest and input counts remain zero.
