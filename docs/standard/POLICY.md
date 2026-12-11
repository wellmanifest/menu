# wellmanifest/menu 0.1.0 — menu policy

MUST, MUST NOT and SHOULD express requirement, prohibition and recommendation.
`docs/standard/policy.json` is the machine-readable companion; this document
describes its meaning. HOME is `wellmanifest`; adopting projects own their menu
data, routes and product identity.

## MENU-001 — Declarative menu document

A consumer MUST declare menu items in one `wellmanifest.menu/v1` document (or
its OQL/YAML/JSON codec). Renderers MUST NOT hard-code item lists, order or
labels. Changes to the menu are configuration changes, not source edits.

## MENU-002 — SVG icons only

Menu icons MUST come from a named SVG registry referenced by stable icon ids.
Emoji and raster images MUST NOT be used. Every icon MUST use a
`0 0 24 24` viewBox, MUST NOT contain hard-coded colours, and MUST colour
through `currentColor` (stroke/fill) so themes and CSS variables apply.
A referenced icon that is missing or violates this contract is a conformance
error. The renderer MUST expose the icon as decorative (`aria-hidden`,
`focusable="false"`); the accessible name belongs to the menu item.

## MENU-003 — Themed colour

Icon and label colour MUST derive from `currentColor`/CSS custom properties.
Hard-coded hex/RGB colours in the icon or menu chrome MUST NOT be required for
correctness. The same menu MUST work in the project's light, dark and
high-contrast themes.

## MENU-004 — Items, order and groups

Every item MUST declare `id`, `path`, `labelKey`, `icon`, `order`, `group` and
`roles`. Ids MUST be unique, the order MUST be explicit, and groups MUST be
named. Labels MUST be i18n keys; literal menu prose MUST NOT be embedded in the
item data. Renderers sort by `order` and group by `group` deterministically.

## MENU-005 — Role and user access

Item `roles` and `roleOverrides`/`userOverrides` define menu visibility.
The menu is NOT a security boundary: the server MUST enforce route and action
authorization from the authenticated session. A URL parameter or local storage
role MUST NOT grant authority. When the authenticated role is unavailable the
renderer MUST fail closed for privileged items.

## MENU-006 — Toggle and presentation

The menu MUST expose the orientation/labels toggle as its first item.
Short click MUST toggle horizontal/vertical orientation; long press (300–1500
ms) MUST toggle labels (icons-only ↔ icons+labels). The state SHOULD persist
per user. The renderer MUST provide accessible equivalents (keyboard/focus),
visible focus, adequate touch targets and reduced-motion handling.

## MENU-007 — Persistence

The effective menu settings MUST serialize to the `wellmanifest.menu/v1`
document (orientation, labels, toggle, groups, items and overrides). The
document MUST be storable as deployment configuration through the project's
OQL/YAML/JSON codec. Server-side writes require system/administrator authority;
reads are filtered by the authenticated role/user. The menu document MUST NOT
carry secrets.

## MENU-008 — Accessibility and i18n

The renderer MUST expose navigation landmarks (`nav`), group labels, current
item state and the toggle state (`aria-pressed`) to assistive technology.
Group headings and item labels MUST come from the consumer's i18n catalog.
Icons MUST NOT replace the accessible item name.

## MENU-009 — Conformance

Every adopting project SHOULD run the conformance checker on its menu document
and icon registry. The checker MUST reject: missing required fields, duplicate
ids, emoji in menu strings, missing or non-SVG icons, icons without
`currentColor`/with hard-coded colours, invalid orientation/labels/toggle
values, unknown role-override ids and invalid paths.

## MENU-010 — Adoption and reference

The reference implementation is the OqlOS frontend files listed in the
[README](../README.md#reference-implementation). Adopters SHOULD reuse the same
model, SVG registry contract and serializer. A local PASS is evidence of
conformance only; it grants no merge, publication or runtime authority.
