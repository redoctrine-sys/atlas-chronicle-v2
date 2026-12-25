# Note for the asset-rename lane — external-name exception

Skipper ruling, 2026-12-25 18:06 WIB: a file from an external
source/repository whose licence or credit prescribes its own
naming keeps its original name; the repo naming rule does not
apply to it.

Action for the rename lane, before committing:
1. Revert renames of external files (Alegreya fonts, Cliopatria,
   Natural Earth, and any other licensed/credited external file)
   back to their original names.
2. Mark each such file `"external-name": true` in its folder's
   `assets/MANIFEST.json`, with source + licence recorded.
3. Delete this note in the same commit.

Canonical rule: root README, "External-name exception".
