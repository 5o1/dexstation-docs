---
title: Run a simulation
weight: 10
---

# Run a simulation

## Start the service

1. From a dexstation checkout, install the web server and the pinned simulator in an isolated environment. The command below uses CPython 3.12 on Linux x86-64 with glibc 2.35 or newer. Use a renderer host with a working NVIDIA driver and FFmpeg with NVENC for live video.

   ```sh
   python3.12 -m venv .venv
   . .venv/bin/activate
   python -m pip install '.[web,sim]'
   ```

   Run `dexstation-server --help` to check the installation. The server prints its command-line options.
2. Prepare the AR5 and G20 assets in a workspace. Use the pinned archive destinations in the checkout's `references/external_resources.json`. The resource notes in `references/robot_assets.md` cover provenance and asset permissions.

   ```sh
   export DEXSTATION_WORKSPACE=/path/to/workspace
   python scripts/fetch_resources.py --workspace "$DEXSTATION_WORKSPACE"
   # Extract the G20 PBR archive at its ledger destination.
   python scripts/derive_ar5_08_arms.py --workspace "$DEXSTATION_WORKSPACE"
   python scripts/derive_g20_l25_hands.py --workspace "$DEXSTATION_WORKSPACE"
   ```

   The workspace contains the derived arm and hand descriptions. If the selected simulation profile calls for a resource outside the workspace, resolve its path before starting.
3. Create a site file using the [site example](../reference/site.md). Set the paths below and use a free, local port. If the simulation interpreter differs from the server interpreter, set `simulation.python` in the site file. For a rasterized operator view, set `operator.main_view_renderer.renderer` to `raster`. See [Site configuration](../reference/site.md).

   ```sh
   export DEXSTATION_WORKSPACE=/path/to/workspace
   export DEXSTATION_DATA=/path/to/recordings
   export DEXSTATION_SITE_CONFIG=/path/to/site.local.json
   dexstation-server --host 127.0.0.1 --port 18880 --task empty --source udp
   ```

   The server prints its loopback URL. Open it in Chrome or another Chromium browser with H.264 WebCodecs support. For a remote simulation host, forward the chosen port over SSH and open the forwarded local URL.

## Run Empty table

1. Select **Simulation**, **AR5 / G20 bimanual bench**, **Empty table**, **udp**, and **sapien**. Leave **Motion** on `auto` for the configured profile selection. Use **udp** to see the scene without a connected input producer. Start the producer separately when you want motion. For **replay**, choose a saved file in **Replay file**, or use **Replay** on an existing episode.
2. Select {{< control "start-session" >}} **Start session**. The session chip reaches **Running**. With live input, a part in **ARMS AND HANDS** shows yellow **Waiting** before its first command arrives or when its input goes stale. CAM 3 shows the bench, and the status strip shows a frame rate. Session fields are read-only and display the settings in use.
3. Select {{< control "table-top" >}} **Table top view** to show the overhead pane. Select a camera's {{< control "enlarge" >}} **Enlarge** button and press **Esc** to restore it. The session clock keeps advancing as the layout changes.
4. To save a run, follow [Record and read an episode](recording.md). When finished, select {{< control "stop-session" >}} **Stop session**. The session chip shows **Stopped**. Live video ends and the session settings become editable.

To see a task with an object and an evaluation, stop the session, select **Tabletop cube grasp**, and start again. Its **Reset cube** button resamples the cube. **Height** reports the cube's current Z coordinate in meters. The task marks success when the configured lift threshold is held for the configured time.
