# wellmanifest/menu

`wellmanifest/menu` defines how applications declare, render and persist
navigation menus. The implemented standard is **0.1.0**, as declared in
[VERSION](VERSION). Consumers ADOPT the pack; menu data, routes and product
identity remain in the adopting project.

## Why a menu standard

Navigation is where ordering, role access, iconography and persistence usually
drift apart. This standard keeps one declarative menu document as the source of
truth and fixes the presentation contract: deterministic order and groups,
role/user visibility, vertical/horizontal orientation, compact labels, and
**SVG icons only**.

Emoji are not portable: glyphs differ across operating systems, fonts and
colour themes, and they cannot be recoloured reliably. SVG icons inherit
`currentColor`, follow the active theme and high-contrast modes, and are
checked by the conformance tool.

## Model

One `wellmanifest.menu/v1` document declares:

- `items[]` with `id`, `path`, `labelKey` (i18n key), `icon` (SVG registry id),
  `order` (explicit integer), `group`, `roles` and optional `users`/`visible`;
- `groupLabels` for visible group headings;
- `orientation` (`horizontal` | `vertical`) and `labels` (labels vs. icons-only);
- `toggle` — the first navigation item that switches orientation on click and
  labels on long press (`longPressMs`, 300–1500 ms);
- `roleOverrides` / `userOverrides` with `hide` and `order` lists.

Rendering rules: sort by `order`, group by `group`, filter by the authenticated
role/user, and never hard-code menu items in the renderer.

The menu is **not** a security boundary. The server MUST enforce route and
action access from the authenticated session; a URL query parameter such as
`?role=system` is never authority.

## SVG icon contract

- Icons are SVG from a named registry (`icons/<id>.svg`); the menu references
  stable ids, never emoji or raster images.
- Every icon declares `viewBox="0 0 24 24"`, has no hard-coded colours and uses
  `currentColor` for stroke/fill so CSS variables and themes control colour.
- Renderers expose icons as `aria-hidden="true"`/`focusable="false"`; the
  accessible name belongs to the menu item/label.
- A missing or non-conforming icon is a conformance error.

The reference icons live in [icons/](icons/).

## Presentation

- The toggle is the **first item** of the full menu. Short click toggles
  horizontal/vertical; long press toggles labels (icons-only ↔ icons+labels).
- Orientation and label state persist per user (`localStorage` in the
  reference implementation) and can be exported into the menu document.
- Provide keyboard/assistive equivalents for the pointer gestures, visible
  focus, adequate touch targets and `prefers-reduced-motion` support.
- Group headings and item labels come from i18n keys; the menu renderer never
  embeds language-specific prose.

## Persistence

The current state is serialized to the `wellmanifest.menu/v1` document and can
be stored as deployment configuration (OQL/YAML/JSON codecs in adopting
projects). Server-side writes require system/administrator authority; reads are
filtered by the authenticated role/user. The serializer is part of the
reference implementation.

## Reference implementation

- [OqlOS](https://github.com/oqlos/oqlos):
  `frontend/src/config/menu.config.js`, `frontend/src/config/menu.icons.jsx`,
  `frontend/src/components/SharedNav.jsx`, `frontend/src/styles/global.css`.
- The reference menu is [examples/oqlos-menu.json](examples/oqlos-menu.json);
  the icons are the shared [icons/](icons/) set.

## Validation

```bash
python3 standard/menu_check.py --config examples/oqlos-menu.json --icons icons
python3 -m unittest discover -s tests
python3 standard/menu_check.py --self-test
```

The checker validates the document structure, item/group order, role and user
overrides, required SVG icons, `currentColor` usage and the emoji-free rule.
Local PASS grants no execution, review, merge or publication authority.

## Documentation

- [Standard policy](docs/standard/POLICY.md)
- [Machine policy](docs/standard/policy.json)
- [Menu schema](models/menu.schema.json)
- [Reference menu](examples/oqlos-menu.json)
