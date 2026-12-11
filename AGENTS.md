# AGENTS.md — wellmanifest/menu

Read [README.md](README.md) and [docs/standard/POLICY.md](docs/standard/POLICY.md)
before changing a consumer menu.

- Menu items MUST be data (`wellmanifest.menu/v1`); do not hard-code them in a
  renderer.
- Icons MUST be SVG from the named registry, `0 0 24 24`, `currentColor`, with no
  hard-coded colours. NEVER use emoji or raster icons in menu data or chrome.
- The toggle MUST be the first menu item: short click toggles orientation, long
  press (300–1500 ms) toggles labels.
- Role/user menu visibility is not authorization. The server MUST enforce access
  from the authenticated session; `?role=` and local storage are not authority.
- Run `python3 standard/menu_check.py --config examples/oqlos-menu.json --icons icons`
  and `python3 -m unittest discover -s tests` before reporting completion.
  A local PASS grants no merge, publication or runtime authority.
