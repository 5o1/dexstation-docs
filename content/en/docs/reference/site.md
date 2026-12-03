---
title: Site configuration
weight: 40
---

# Site configuration

The site file is a JSON object for a deployment. Set `DEXSTATION_SITE_CONFIG` to its path and restart the service after editing it. The loader merges the file into its defaults recursively, then validates it. `DEXSTATION_WORKSPACE` and `DEXSTATION_DATA` override the workspace and data locations. Use `GET /api/v1/config` to check effective session defaults.

This example sets the data directory, local workbench directory, and rasterized main operator view. Replace the data path with your own.

```json
{
  "data_root": "/path/to/recordings",
  "workbenches": {"extra_root": "benches"},
  "operator": {
    "main_view_renderer": {"renderer": "raster"}
  },
  "collection": {"task": "empty"}
}
```

## Fields

Generated from `src/dexstation/contracts/schemas/site.schema.json` at revision `1ef9035`. Dotted paths identify nested keys. `<key>` denotes a configurable map entry. **Required** applies within the containing object, when supplied. Process and device settings are shown as keys and types.

{{< source "site-fields.md" >}}
