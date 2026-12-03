---
title: Workbench schema
weight: 50
---

# Workbench schema

A workbench declaration selects and patches a resolved workbench profile. The [workbench guide](../guides/workbench.md) has the source declaration and a working starting point.

| Declaration field | Meaning |
| --- | --- |
| `id`, `title`, `version` | Unique lowercase identifier, console title, and revision string. |
| `extends` | Parent workbench ID or `null` for a root. |
| `modes` | Mode IDs. Inherit the parent's modes by omitting this field on a child. |
| `profile` | An inline profile patch or relative file path. |
| `remove` | Map from a section path to the names of entries to remove. |

## Resolved profile fields

Generated from `src/dexstation/contracts/schemas/workbench.schema.json` at revision `1ef9035`. Dotted paths identify nested keys. `[]` identifies fields in list entries. `<key>` denotes a configurable map entry. **Required** applies to the containing object or variant.

{{< source "workbench-fields.md" >}}

## Camera entries

The `cameras` arrays in workbenches and tasks both use `src/dexstation/contracts/schemas/camera.schema.json`. Set the real and simulated fields for the views the camera supplies.

{{< source "camera-fields.md" >}}
