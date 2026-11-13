# Subject Workspace Skeleton

This is a structural template for a future subject workspace. It contains no subject facts, blueprints, research, answer keys, or production chapters. Copy it only through a reviewed subject creation task, then replace the workspace name and add a subject-specific spec and inventory.

## Invariants

- Keep all eight pillars and their subfolders inside one subject root.
- Never place one subject's research or communication in another subject's workspace.
- Every functional directory has a direct `temp/` folder. Do not create nested `temp/temp/` folders.
- Keep temporary files inside the nearest `temp/`; promote durable material to its owning pillar.
- Initialize an explicit subject ID, title, spec version, and owner before the workspace is activated.
- A skeleton does not authorize blueprint generation or production authoring.

The template generator and its validation tests are planned work. Until they exist, copy the directory only through a controlled review and verify the resulting tree with the repository checks.
