---
title: Write a task configuration
weight: 50
---

# Write a task configuration

**Empty table** is a profile without task objects or actions. **Tabletop cube grasp** adds a rigid body, observations, feedback cells, and a reset action. Use their `data/task.json` files under `src/dexstation/task_plugins/` as starting points.

{{< capture "tabletop-cube" "Tabletop cube grasp with the cube visible in CAM 3 and the task result, height, and Reset cube controls below the grid" "The cube appears in CAM 3, and the task cells appear below the grid." >}}

1. Copy `tabletop_cube_grasp/data/task.json` into a task directory. Set `schema` to `dexhand-task-v1` and choose a unique `id`, `title`, and `version`. List compatible workbench IDs, or use an empty `workbenches` array for any compatible bench. Keep `backends.sapien` for online simulation. Use `recording.format` to identify the task layer and `recording.mode` to [select streams](recording.md#record-task-specific-data).
2. Define an object in `objects`. Place it relative to a named frame and declare which bodies it can collide with. The source example defines this cube. Its `half_extents` give a 5 cm side length. The `table_top` pose places its base on the surface before randomization.

   {{< source "cube-object.json" "json" >}}

3. Declare observations and actions. The cube task exports `cube_pose` and `cube_contact`. Its `object_lifted` evaluator uses `height_m: 0.1` and `hold_s: 1.0`. Its `reset` action uses `resample_objects` and sets `while_recording` to `forbidden`. The `controls` cell offers **Reset cube** with shortcut **T**. The `values` cell reports **Height** and the `banner` cell reports the evaluation.
4. Add camera views. Use `cameras` for [full camera declarations](../reference/workbench.md#camera-entries) or `auxiliary_cameras` for positioning views. Here is the `table` positioning camera from **Empty table**. With `object: null`, its vectors are in world space. A named object makes them relative to its composed root. Use `record` to include this camera in a rendered episode.

   {{< source "empty-table-camera.json" "json" >}}

   To give a camera a specific grid title and weight, add a pane such as `{"id":"overhead","title":"Overhead","camera":"table","weight":10,"modes":["simulation"]}`. A pane uses either `camera` or `module`. Put readouts or buttons below the grid with `cells`. Use `modes` or `visible_when` to control when a view appears.
5. To expose a session option, specify its UI label, type, default, sources, and modes. This example adds a field for UDP simulation.

   ```json
   {
     "session_options": {
       "placement": {
         "type": "enum",
         "label": "Placement",
         "values": ["center", "offset"],
         "default": "center",
         "sources": ["udp"],
         "modes": ["simulation"]
       }
     }
   }
   ```

   The console shows **Placement** for that combination. API callers use `"task_options":{"placement":"offset"}`. A plugin can read the value from its context and apply it to its own behavior. See [Write a task plugin](plugins.md).
6. Validate the task, then install it as a plugin to add it to the console catalog. For a first API-only test, pass the absolute task directory as `task` in a simulation start request.

   ```sh
   dexstation task validate /path/to/task --json
   ```

   The validator returns `"valid": true`. Add `--workspace /path/to/workspace` to verify external asset references. In a running session, check that the cube, camera views, and task cells appear and that Reset cube changes the recorded pose between recordings.

The [task schema](../reference/task.md) lists the field types. The [HTTP reference](../reference/http.md#start-and-stop-a-simulation) shows a session start request.
