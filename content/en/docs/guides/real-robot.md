---
title: Run a real robot
weight: 20
---

# Run a real robot

Use a commissioned bench with the real-mode service installed, approved calibration and limits, and a trained operator at the physical emergency stop. Follow the bench's operating procedure for power, workspace clearance, and commissioning.

1. Select **Real robot**. Choose the commissioned **Workbench**, an allowed **Task**, and the live **Input** configured for your bench. The tab stays selected and the form offers the supported workbench and inputs. Open **Camera** and check the bound views before moving a part.
2. Select {{< control "start-session" >}} **Start session** and check the **ARMS AND HANDS** pane. The session chip shows **Running**. Each disabled part shows **Off**. Enabling a part on deployments that support idle start can also open a session.
3. When the work area is clear and the approved procedure calls for initialization, use the appropriate {{< control "init-left" >}} Init control. **Raise left arm forward**, **Raise right arm forward**, and **Raise both arms forward** request arm initialization. The corresponding **Open** controls open the selected hands. The button is disabled while that part's request is pending. Wait for the operation to finish. Read the message area if Init fails.
4. Put the master controls in the bench's approved starting position. Select the outline of the arm or hand to enable that part. The outline leaves gray **Off**. The part shows yellow **Waiting** while matching or when command input is missing or stale. Green **Following** means the part has accepted live commands. Check each intended part before moving on. If a part stays yellow, check its input light, the **STATUS** pane, and the reported reason. If it shows red **Fault**, stop and resolve the reported device, writer, or watchdog error before re-enabling it.
5. Use the physical camera and **STATUS** pane to confirm observed movement as you operate. To stop following on one part, select that part again and confirm **Off**. Use [Record and read an episode](recording.md) to save data, then select {{< control "stop-session" >}} **Stop session** and verify the session has stopped.

## Stop during operation

- For an emergency, use the bench's physical emergency stop and follow the local emergency procedure.
- In Real robot, the first {{< control "stop-session" >}} **Stop session** press requests **Halt** and session stop. Halt asks the arm writer to hold its current reference and latches hand position output off. If the same session is still active, another press requests software **E-stop**, which requests arm power-off and readback. Confirm the physical state through the local procedure.
- Leave the bench stopped after a fault or emergency until the operator completes the local inspection and reset procedure. Start a new session and check part states before re-enabling following.

The [console layout](../console.md#arms-and-hands-colors-and-init) shows the part colors and Init icons.
