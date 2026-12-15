# Dub Force Siren on stock Force 3.10.1

This package is for **Akai Force (Gen1, ARMv7)** running **stock MPC OS
3.10.1**. It is the same Dub Force Siren 2.1.0 binary, presets and skin,
with a `plugin.json` for the external plugin loader. It does not update
firmware, use SSH, or require the installer from the older release.

1. Save your current project. Enable External Plugin Support in
   Menu → Preferences → Enhancements.
2. Download the [stock 3.10.1 package](https://github.com/no3z/mpc-dubsiren/releases/tag/stock-2.1.0-force-3.10.1).
3. Unzip it and copy the whole `Dub Force - VST - Dub Force Siren` folder
   into `VST2 Plugins` at the root of your drive.
4. Choose Dub Force Siren from the instrument plugin browser. Avoid keeping
   two copies in the external plugin search paths.

The maintainer confirmed the manual-install candidate worked on Force 3.10.1.
Gen2 and other MPC models were not verified. The older
[2.1.0 release](https://github.com/no3z/mpc-dubsiren/releases/tag/v2.1.0)
and its installer are unchanged.

## Repackage and check

From the repository root, using Python 3:

```sh
python3 tools/package_stock_3101.py \
  dist/Dub-Force-Siren-2.1.0-mpc-armv7.zip \
  Dub-Force-Siren-2.1.0-Force-3.10.1-Stock.zip
```

The script pins the original ZIP's SHA-256, preserves all 42 payload files
byte for byte, and checks the stock manifest, ARM binary and archive contents.
The Release page lists the SHA-256 of the uploaded ZIP.
