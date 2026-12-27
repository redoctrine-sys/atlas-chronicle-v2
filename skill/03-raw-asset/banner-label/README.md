# banner-label

Banners, party tags, legend and place labels. Specific folder directly in `03-raw-asset/` —
Skipper deleted the icons-tokens container 2026-12-26
10:56 WIB ("atau malah dihapus aja icon token, langsung
spesifik, flag, troop dll"); this asset kind is its own
home. Rules in `creator/banner-label-rules.md`, code in
`creator/scripts/`, images in `result/`, per-file source
and licence in `result/MANIFEST.json` where present.
Changelog records who changed what and why; `VERSION`
matches the top entry.

Folder rule (code in `creator/`, images in `result/`):
canonical home is `../README.md` (Skipper 2026-12-26).

Banner [LOCKED Skipper 2026-12-26]: banner marks troop units
only on world/regional/tactical (far/mid zoom); war/micro uses
troop + leader CoA shield, no banner. The CoA sits directly on
the cloth; cloth colour is modified so it never collides with
its CoA (dominant colour changed, machine check in
`banner_coa.py` [LOCKED 11:08 WIB]).

Banner kain set 20261226 SUPERSEDED 2026-12-27 oleh set troop
generatif fill dua layer 20261227 di result/ (layer1 base alpha +
layer2 CoA aset centered margin >=8px, status UJI); jangan pakai
set lama untuk render baru. Banner-nama tetap terkunci.

Final banner model lama [SUPERSEDED 2026-12-27, dulu LOCKED 2026-12-26]:
alpha-clean five forms with twist (swallowtail, shield, rounded,
V-point, Hravenian), bearer white fill clean alpha, banner
untouched; generative bases + colour/texture bases + real CoA
examples in `result/` (gemini-detail set, 80 files), rendered by
`creator/scripts/banner_gemini_detail.py`. All older banner
models (variant-3 code, Pinterest gonfalon, Pinterest-2 vintage,
Gemini 4-form, generative base) were deleted 2026-12-26 cleanup
(git history 49aa713).

Banner-nama (name plaque) [LOCKED Skipper 2026-12-26 20:48 WIB]:
generative Kowalski torn-parchment plaque, three separate alpha
layers (banner / CoA / font) on one aligned canvas, CoA at the
locked size (x1.5879 plaque height), finished placement example
attached in `creator/banner-label-rules.md`; rendered/checked by
`creator/scripts/banner_name.py`. The 3 earlier candidate sheets
are superseded, kept as history.
