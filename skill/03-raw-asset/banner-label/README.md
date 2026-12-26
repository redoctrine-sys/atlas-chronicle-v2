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

Banner [LOCKED Skipper 2026-12-26]: variant-3 banner marks
troop units only on world/regional/tactical (far/mid zoom);
war/micro uses troop + leader CoA shield, no banner. The
CoA sits directly on the cloth — no empty shield filled
first. The cloth is plain, one flat colour with no
fold/bend effect or shading, CoA directly on the plain
colouring [LOCKED Skipper 2026-12-26 11:12 WIB]. Cloth
colour is modified so it never collides with
its CoA: the dominant colour is changed (darkened, then
lightened, then neutral companion) under the machine check
in `banner_coa.py` [LOCKED Skipper 2026-12-26 11:08 WIB].
Example alpha PNGs for 8 parties in `result/`, rendered by
`creator/scripts/banner_coa.py`. The banner base is made
generatively and the real CoA stacked on top [LOCKED
Skipper 2026-12-26 11:17-11:18 WIB]: 10 cloth-colour
generative bases plus 8 stacked examples in `result/`,
rendered by `creator/scripts/banner_generatif.py`.

Banner form is now the vintage heraldic gonfalon [LOCKED
Skipper 2026-12-26 11:29 WIB, Pinterest pin
610519293262255902 "pakai ini aja"]: vintage hand-drawn
heraldic illustration, tall narrow hanging banner, rounded
top, long sharp pointed bottom tip, horizontal crossbar
with ornate finials, thin vertical pole below the tip,
gold edge trim, side ribbons/tassels, muted aged colours,
thin ink outlines, lightly textured flat colouring, CoA
stacked symmetrically in the centre. Generative base +
10 cloth-colour bases + 8 stacked examples in `result/`,
rendered by `creator/scripts/banner_pinterest2.py`. This
replaces the first-pin gonfalon form (1147925392571646656)
and the variant-3 form; older assets are kept, not deleted.
