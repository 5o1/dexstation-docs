---
title: Run a certified rollout
weight: 70
---

# Run a certified rollout

A rollout is a timed list of target angles for both arms. Preflight checks it offline against the commissioned workbench, arm model, motion settings, and limits. A certificate identifies the checked inputs so the service can use the same rollout for simulation preview and authorized real execution.

Use a service with commissioning and rollout support. Run the commands on the service host or through its loopback tunnel. The examples use `jq` to build and read JSON.

## Preflight

1. Save a rollout as `rollout.json`. The platform's example shows one segment. Each arm array has seven joint angles in controller-frame radians. Segment times are relative milliseconds. The first starts at zero, later start times strictly increase, and all starts precede `duration_ms`.

   {{< source "rollout.json" "json" >}}

2. Save the intended start angles as `start.json`, keyed by `left_arm` and `right_arm`. For a physical run, use fresh controller-frame measurements from the commissioned bench. In Real robot, `GET /api/v1/real/arm-joints` reads the cached sample. When the session is stopped, the authorized operator can request a fresh sample with `POST /api/v1/real/arm-joints/acquire` and read `arms.<part>.q_rad`.
3. Submit the plan once.

   ```sh
   api=http://127.0.0.1:18880/api/v1

   post() {
     curl -fsS -H 'Content-Type: application/json' \
       -H 'X-Dexstation-Client: operator' --data "$2" "$api/$1"
   }

   payload=$(jq -n --slurpfile rollout rollout.json --slurpfile start start.json \
     '{rollout: $rollout[0], start_pose_rad: $start[0], task: "empty"}')
   job=$(post rollouts/preflight "$payload" | jq -er .preflight_id)
   curl -fsS "$api/rollouts/preflight/$job" | jq '{status, checked_ticks, total_ticks, error}'
   ```

   the POST returns `202` and a `preflight_id`. Repeat the GET until `status` is `certified` or `failed`. If it fails, read `error` and correct the plan or configuration. If it succeeds, read the certificate, arrival times, and any reported warnings.

## Preview

1. Stop the current session, select **Simulation**, and keep the console open.
2. Read the certificate ID from the completed job and start the preview.

   ```sh
   certificate=$(curl -fsS "$api/rollouts/preflight/$job" | jq -er .certificate.certificate_id)
   selection=$(jq -n --arg id "$certificate" '{certificate_id: $id}')
   post rollouts/preview "$selection" | jq '{status, session_id}'
   ```

   the response reports `starting` and a session ID. Watch the motion from CAM 3 and the overhead view. Check the final session state in `GET /api/v1/status`. Stop the preview if it needs to end early.

## Execute on the commissioned bench

1. Follow the local motion authorization and workspace-clearance procedure. Stop the preview and select **Real robot**. Confirm that the real rollout stage is active and that measured joint angles still match the checked start pose. Use a new preflight if the plan, start pose, workbench, motion settings, or control build changed. Confirm the required camera archives for the station's rollout policy.
2. With the on-site operator ready, submit `selection` to `POST /api/v1/rollouts/execute`. The request can also include `recording.cameras` with the allowed camera names for that station. a successful admission returns `202` with `status: arming` and a session ID. Read status for readiness, a refusal, or execution. The session records the certified run.
3. Confirm the final session state and locate the episode in **Events / episodes**. To stop the certified session early and finalize the recording, use **Stop session**. Follow the [real-robot stop procedure](real-robot.md#stop-during-operation) in an emergency.

The [MCP reference](../reference/mcp.md) lists equivalent rollout tools.
