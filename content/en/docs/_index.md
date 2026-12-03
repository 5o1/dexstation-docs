---
title: Overview
weight: 1
---

# Workstation concepts

A **workbench** describes the equipment and its surroundings. A **task** adds the objects, views, observations, actions, and evaluation for a particular experiment. Choose both before starting a session. The workbench and task together define the scene.

| Term | What it means in dexstation |
| --- | --- |
| Workbench | Robot descriptions, mounts, frames, bench geometry, cameras, calibration, and motion limits. A declaration can inherit another workbench. |
| Task | A profile such as **Empty table** or **Tabletop cube grasp**. A task can restrict compatible workbenches and add objects, cameras, views, actions, or scoring. |
| Backend | Engine that runs the scene. SAPIEN is the online simulation backend. MJCF export prepares a scene for offline use with MuJoCo. Real Robot uses the installed real-mode backend. |
| Input source | Producer of commands. UDP receives packets, ROS2 reads topics, and Replay uses a saved episode. Plugins can register more sources. |
| Mode | **Simulation** runs the virtual scene. **Real robot** uses the physical bench and appears when the real-mode service is installed. |
| Session | One running controller with an accepted mode, workbench, task, backend, and input. Start a new session to change its settings. |
| Episode | A saved recording with a manifest, samples, events, and any camera data. A session can produce multiple episodes. |
| Pane | A camera, status display, or task view in the console grid. A cell is a task-provided display or control below the grid. |
| Plugin | Installed Python entry object that adds a task, input source, backend, object type, or observation channel. A task plugin can also provide browser modules. |

Open the [console layout](console.md), or follow [Run a simulation](guides/simulation.md) for the first session.
