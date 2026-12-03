---
title: Write a workbench configuration
weight: 40
---

# Write a workbench configuration

Start with an inherited declaration. The AR5 / G20 example inherits the AR5 / L25 reference and applies a profile and a fixture removal.

{{< source "ar5-g20-declaration.json" "json" >}}

The declaration comes from `src/dexstation/examples/ar5_g20/data/ar5_08_g20_bench_bimanual.workbench.json`.

1. In your site file, set `workbenches.extra_root` to a directory for local definitions. A relative path starts at the site file's directory. Add a file such as `benches/training_bench.workbench.json` and use a unique lowercase ID.

   ```json
   {
     "id": "training_bench",
     "title": "Training bench",
     "version": "1",
     "extends": "ar5_08_g20_bench_bimanual",
     "modes": ["simulation"]
   }
   ```

   the catalog in `GET /api/v1/config` lists `training_bench` and its ancestors. The console lists **Training bench** in Simulation.
2. Add only the profile changes you need. Set `profile` to an inline object or a JSON file relative to the declaration. Use `geometry` for bench surfaces and fixtures, `frames` for named coordinate frames, `robots` for models and mounts, and `cameras` for views. Set `calibration`, `limits`, and `takeover` to the corresponding profile references.
3. Add referenced files beside the profile, or use `workspace://assets/…` for shared model assets. Poses that use a seven-element vector are XYZ in meters followed by quaternion WXYZ. For named collections such as cameras and fixtures, provide a complete item to replace an entry with the same `name`. Use `remove` keyed by section path to drop named entries. See the [resolved profile schema](../reference/workbench.md) for the sections and required fields.
4. Check the effective configuration from an environment with dexstation installed and the site file selected.

   ```sh
   python -c 'from dexstation.profiles.compose import load_workbench; p = load_workbench("training_bench"); print(p["manifest"]["name"], [c["name"] for c in p["cameras"]])'
   ```

   the command prints the resolved manifest name and camera names. The loader checks the merged schema, profile digest, mechanics, and referenced calibration files.
5. Start [a simulation](simulation.md) with **Training bench** and **Empty table**. the bench geometry, robot layout, and camera view match your definition. Use **Table top view** and a scene snapshot to inspect placement.

A task that allows an ancestor workbench also applies to descendants that can run in the selected mode. For Real robot, the workbench must match the configured physical bench or have that bench in its ancestry. Select and validate the physical calibration and limits through your commissioning procedure before using it.
