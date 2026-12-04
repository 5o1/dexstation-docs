---
title: Console layout
weight: 10
---

# Console layout

The top row sets up and runs the session. The next row holds recording, tools, view switches, and stream status. The pane grid shows cameras and live state. The footer holds the camera-only switch, per-input health, and command limit counters.

{{< capture "simulation-console" "Empty table running in Simulation with CAM 3, Table top, Arms and hands, and Status panes" "Empty table runs on the AR5 / G20 bimanual bench with all four parts following UDP commands." >}}

## Session row

| Icon | Control | What it does |
| --- | --- | --- |
| | **Simulation**, **Real robot** | Select a mode offered by the service. Switching stops the current mode and waits for its resources to be released. Use Start session to begin in the new mode. |
| | **Workbench**, **Task** | Choose the equipment profile and experiment. The menu filters tasks by workbench and mode. |
| | **Input** | Choose a command source. **Replay file** appears for Replay. **Clock** appears when the source exposes a time policy. |
| | **Retarget** | Choose how incoming hand data maps to robot hand commands when the input supports retargeting. |
| | **Motion**, **Backend** | Choose a motion profile and engine for the session. |
| | Task settings | A task can add fields for the selected source and mode. |
| {{< control "start-session" >}} | **Start session** | Launch the selected configuration. The state chip moves through **Starting** to **Running**. |
| {{< control "stop-session" >}} | **Stop session** | End the session, including any active episode. |
| {{< control "sound" >}} {{< control "sound-muted" >}} | **Sound** | Toggle console speech and tones. |
| | **Signal** | Show the current feedback source. |
| | **Motion**, **RTF**, warnings | Show the active motion profile, the ratio of simulated time to wall time, and warnings such as **Limits off** or **Realtime session interrupted** when present. |

The controls show the accepted session configuration while a session is starting, running, or stopping. After it ends, the fields return to your previous selections.

## Recording and tools row

| Icon | Control | What it does |
| --- | --- | --- |
| {{< control "record" >}} | **Record (R)** | Start an episode within the session. The group turns red and shows elapsed time and sample count. |
| {{< control "stop-recording" >}} | **Stop recording (S)** | Finish the episode and start saving and checking it. The session keeps running. |
| {{< control "add-note" >}} | **Note (N)** and **Add note** | Press **N** to focus the field. Type a note and add it to the session. |
| | **HAND L**, **HAND R**, **ARM L**, **ARM R** | A light for each command channel. In **Simulation** with live input, green means fresh input. Yellow means the channel has yet to receive input or its last input is stale. Red means the input producer failed. In **Real robot**, the lights can mirror the part states below. |
| {{< control "glove-overlay" >}} | **Glove overlay** | Show or hide the glove overlay. |
| {{< control "glove-skeleton" >}} | **Glove skeleton · tubes** | Toggle the tracked glove skeleton. |
| {{< control "joint-rings" >}} | **Dexhand · joint rings** | Toggle the rendered hand's joint rings. |
| {{< control "snapshot" >}} | **Snapshot** | Set **Delay (s)** and an optional **Label**, then schedule a scene snapshot. **Cancel snapshot** cancels a pending countdown. |
| {{< control "saved-snapshots" >}} | **Saved snapshots** | Open saved camera stills and snapshot metadata. |
| {{< control "glove-recording" >}} | **Glove recording** | Select a hand and label, then follow the guided raw-glove capture. The Record button becomes available with fresh raw glove data from the selected hand in a running ROS2 session. Use **Cancel recording** to end the capture early. |
| {{< control "camera" >}} | **Camera** | In the calibration panel, use **Start camera** and **Stop camera**, toggle **Grid** and **Crosshair**, label and **Take photo**, or use **Start RGB-D recording** and **Stop and save recording**. With Real robot camera bindings, the drawer lists cameras and their main or auxiliary view controls. |
| {{< control "events-episodes" >}} | **Events / episodes** | Open recent commands and the episode library. Use **Replay**, **Void**, **Export LeRobot**, or a named MP4 link on an episode row. |
| {{< control "table-top" >}} {{< control "camera-view" >}} | **Table top view** | Show or hide the overhead camera. Other views, including the second workbench camera, have their own toggles. |

The status strip shows main and auxiliary stream activity, stream metrics, disk availability, and episode integrity. If a recording is interrupted or input health blocks a start, read the warning beside the recording group.

## Pane grid

| Icon | Pane | What to look for |
| --- | --- | --- |
| {{< control "+" >}} {{< control "−" >}} | **CAM 3 · WORKBENCH** | Main camera, with its frame rate and age. A red border marks episode recording. In Real robot, pick the main bound camera with its radio button in **Camera**. Use the add and remove buttons to add or remove auxiliary views. Click an off camera pane to start its preview. |
| | **Table top** and other auxiliary cameras | Extra views from the selected task and workbench. In Real robot, the Camera drawer assigns bound cameras to these positions. |
| | **ARMS AND HANDS** | A top-down drawing with one selectable region per arm and hand. In Simulation it shows input and takeover state. In Real robot with part controls enabled, select a region to enable or disable that part. |
| | **STATUS** | Teleoperation summaries and tables for input, command, and feedback values, plus recording state. |
| {{< control "×" >}} | **Simulation twin** | In Real robot, open the pane to start a simulated view alongside the physical cameras. The close button returns the pane to its still. |
| | Task panes and cells | The selected task can add grid panes and below-grid cells, such as a result, measured values, or a reset button. |

Each grid pane has a title bar with these controls.

| Icon | Control | What it does |
| --- | --- | --- |
| {{< control "pin" >}} | **Pin pane** / **Unpin pane** | Keep an available non-camera pane visible in camera-only mode. Pins and camera-only mode are saved in the browser. |
| {{< control "enlarge" >}} | **Enlarge** | Expand one pane to fill the workspace. Clicking a live camera image also enlarges it. Use the title bar button for information and task panes. |
| {{< control "restore" >}} | **Restore** | Return to the grid. **Esc** also restores it. Camera-only mode suspends enlargement. Switch to **Show all panes** to return to the previous layout. |

Select {{< control "cameras-only" >}} **Show cameras only** in the footer. Cameras and pinned panes get equal 16:9 slots. Select **Show all panes** in the same spot to return to the normal grid. The individual view switches pause while this layout is active.

{{< capture "camera-only" "Camera-only layout showing the main and overhead camera views with Arms and hands pinned" "ARMS AND HANDS stays visible because it is pinned. The footer button is pressed." >}}

### ARMS AND HANDS colors and Init

The legend lists the colors currently in use. **Takeover** is the transition from holding the robot in place to accepting and following a live command stream.

| Legend | Status | Meaning |
| --- | --- | --- |
| {{< status-swatch "off" >}} | Gray · **Off** | The part is off or has no active state. |
| {{< status-swatch "waiting" >}} | Yellow · **Waiting** | The part shows this state when input is missing or stale, or while it matches, holds, recovers, or waits to become ready. |
| {{< status-swatch "waiting" >}} | Yellow · **Initializing** | An Init operation is running for this part. |
| {{< status-swatch "following" >}} | Green · **Following** | The part is following commands. |
| {{< status-swatch "fault" >}} | Red · **Fault** | The part reports a device, writer, or watchdog fault, including a device disconnection. |

The Init controls appear when the active mode offers arm or hand initialization. Hover or focus to read the action before selecting it.

| Icon | Arm control | Hand control |
| --- | --- | --- |
| {{< control "init-both" >}} | **Raise both arms forward** | **Open both hands** |
| {{< control "init-left" >}} | **Raise left arm forward** | **Open left hand** |
| {{< control "init-right" >}} | **Raise right arm forward** | **Open right hand** |

See [Run a real robot](guides/real-robot.md) for the operating sequence and stop procedures.

## Footer readouts

For each input, the footer shows message rate, age of the last message, messages received, and decode errors. **Clamps** shows how often the controller has limited commands. If an input light stays yellow, check the message count and age. If it turns red, check the reported error.
