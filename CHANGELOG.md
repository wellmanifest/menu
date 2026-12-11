# Changelog

All notable changes to `wellmanifest/menu` are recorded here.

## [0.1.0] - 2026-12-11

- Establish the declarative `wellmanifest.menu/v1` menu document (items,
  order, groups, role/user overrides, orientation, labels, toggle).
- Normative SVG-only icon contract: named registry, `0 0 24 24` viewBox,
  `currentColor`, no emoji or raster images, decorative rendering.
- Toggle contract: first menu item, short click toggles orientation, long press
  toggles labels.
- Server-side access boundary and OQL/YAML/JSON persistence with the serializer.
- Conformance checker, reference OqlOS menu and icon set.
