# asset-bench

A tkinter toolkit for 3D asset production. I wrote it in 2022 for the parts of asset work that
are pure bookkeeping: Fast pacing the production of scanned assets. 

Standard library only. One small window, popout windows per asset.

## Running it

```
python AssetManager.py
```

Start it from this folder, the configured paths are relative. The first launch creates
`toolConfig.json` and `routineConfig.json`, then set your three directories in File, Tool
Settings: templete source, assets output, delivery mirror. Python 3.11 or older, the copy
helpers in `FileUtils.py` still import `distutils`.

## What it does

- scaffold: copies the blank tree in `Templete/` into `Assets/<name>` and renames the `rc-` and
  `working-` folders to match the asset
- one frame per asset in the session, a master flag, and the same frames reopened next launch
- bake preset manager: lowpoly, highpoly, texture sets and bake tool saved as named presets in
  `assetConfig.json`
- delivery mirror: pulls the exr, hip, zip and fbx out of a working tree into the mirror
  structure
- keyword pad: click the things you worked on, it assembles a short text block and copies it

## Notes

It is plain tkinter, one class per window, everything built inside `__init__`. No framework, no
generated code. If you learned tkinter by reading somebody else's messy daily-use tool and taking it
apart, that is what this repo is for. Go read it.

MIT licensed, see `LICENSE`.
