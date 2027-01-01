# Perhaps Purloined manifests

This repository is a versioned collection of the independent manifest
repositories used by Perhaps Purloined:

- [`addon/`](addon/) vendors
  [`pp_addon_manifest`](https://github.com/Perhaps-Purloined/pp_addon_manifest).
- [`item/`](item/) vendors
  [`pp_item_manifest`](https://github.com/Perhaps-Purloined/pp_item_manifest).
- [`ase/`](ase/) vendors
  [`pp_ase_manifest`](https://github.com/Perhaps-Purloined/pp_ase_manifest).

The individual repositories remain authoritative for their own formats,
history, schemas, and releases. This repository pins combinations that have
passed compatibility validation. Updating one manifest does not update the
other automatically.

## Updating a pin

1. Check out a release in the affected submodule.
2. Update [`compatibility.json`](compatibility.json).
3. Run `./scripts/verify.sh`.
4. Commit the submodule and compatibility changes.

Composite releases describe tested combinations; consult the original
repositories when an older version of an individual manifest is needed.

## Cloning

```sh
git clone --recurse-submodules https://github.com/Perhaps-Purloined/pp_manifests.git
```
