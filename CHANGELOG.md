# Changelog

## 1.1.0 (2026-12-28)

Security release. Thanks to the community member who reported security problems in our tools.

### Security
- **Medium:** merchant text settings (headings, review texts, names, labels, button text, countdown end date) were printed into the page without escaping. HTML or scripts entered in the theme editor (by a staff account, a compromised account or pasted from an untrusted source) ran on the storefront (stored XSS). All text settings are now escaped (`| escape`, review text with `| escape | newline_to_br`).
- **Low:** the free shipping bar added document event listeners on every theme editor re-render and never removed them. They are now removed in `disconnectedCallback`; failed or unexpected `/cart.js` responses are ignored.
- **Low:** the countdown could throw if its wrapper was missing and started a second timer on re-render. Fixed.

### Added
- `tests/test_sections.py`: escaping lint, schema check, JavaScript syntax check (Node.js), no external scripts or `innerHTML`.
- Section-builder skill rules: escape all texts, `textContent` only, clean up listeners, treat screenshot text as design input.
- Testimonial photos get fixed `width`/`height` (no layout shift).

### Breaking changes
- HTML typed into text settings (for example `<br>` in a heading) is now shown as text instead of being rendered. Review texts keep their line breaks.

## 1.0.0
- First release.
