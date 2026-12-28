<div align="center">

# Shopify Sections Starter

**3 free, conversion-focused sections for any Shopify Online Store 2.0 theme.**
No app. No monthly fee. No tracking. Copy, paste, customize in the theme editor.

[![Shopify OS 2.0](https://img.shields.io/badge/Shopify-OS%202.0-95BF47)](#install-2-minutes)
[![Sections](https://img.shields.io/badge/sections-3-ff6b00)](#the-sections)
[![No app](https://img.shields.io/badge/apps-none-black)](#install-2-minutes)
[![License: MIT](https://img.shields.io/badge/license-MIT-black)](LICENSE)

</div>

## The sections

| Section | Why it sells |
|---|---|
| [`gz-countdown-bar`](sections/gz-countdown-bar.liquid) | Live countdown for sales and drops with a call-to-action button. Hides itself or swaps the text when the timer ends. |
| [`gz-free-shipping-bar`](sections/gz-free-shipping-bar.liquid) | "Only €12.40 left until FREE shipping" with a progress bar that updates live when the cart changes. Raises average order value. |
| [`gz-testimonials`](sections/gz-testimonials.liquid) | Swipeable review cards with stars, name and photo. Up to 12 reviews, pure CSS scroll-snap, no slider library. |

Every text, color and number is editable in the theme editor. CSS is scoped to the section, JavaScript is wrapped in custom elements so it survives theme-editor re-renders. Tested with Dawn and other OS 2.0 themes.

## Install (2 minutes)

1. Shopify admin → **Online Store → Themes → ⋯ → Edit code**
2. In **Sections**, click **Add a new section**, name it like the file (e.g. `gz-countdown-bar`)
3. Replace the content with the file from this repo and **Save**
4. Go to **Customize → Add section** and pick the GZ section

Tip: duplicate your live theme first and try the sections on the copy. The steps are the same on Windows, macOS and Linux (everything happens in the Shopify admin). With Shopify CLI, copy the files into your theme's `sections/` folder.

## Security (new in 1.1.0)
- All merchant texts are escaped in Liquid and inserted with `textContent` in JavaScript, so a setting cannot inject HTML or scripts into the storefront (XSS).
- No external scripts, no tracking, no `innerHTML`.
- Event listeners and timers are removed when the theme editor re-renders a section.
- `tests/test_sections.py` checks all of this automatically (`python3 -m unittest discover tests`).
Details: [SECURITY.md](SECURITY.md), [CHANGELOG.md](CHANGELOG.md).

## Want more?

These three are free samples from the Genzlabs section shop. The premium sections add animations, 3D/motion effects, free gift bars, bundle builders, sticky add-to-cart and more:

👉 **[Animated Shopify sections from 15 EUR](https://genzlabs.de/en/products/)** (one-time purchase, no app, no monthly fee)

Also by Genzlabs:
- 🛍️ [Shopify store setup and themes](https://genzlabs.de/en/shopify/)
- 📈 [Echte Marge](https://genzlabs.de/en/echte-marge/): real profit per product for Amazon, eBay, OTTO and Kaufland sellers ([Chrome extension](https://chromewebstore.google.com/detail/aljdpnffmdemecpjedihglhbllbhgclc))
- 🧩 [Free Claude Code skills](https://github.com/matrix5598/claude-code-skills-free), incl. a skill that builds new Shopify sections for you

## Feedback

Used a section in your store? Tell us how it went in an [issue](../../issues) or [on genzlabs.de](https://genzlabs.de/en/). Feature requests welcome.

## Deutsch
Drei kostenlose Sections für jedes Shopify-OS-2.0-Theme: Countdown-Leiste, Gratisversand-Fortschrittsbalken und Kundenbewertungen. Ohne App, ohne Abo, ohne Tracking. Version 1.1.0 maskiert alle Texte aus dem Theme-Editor sauber (Schutz gegen eingeschleusten Code) und räumt Event-Listener beim Neuladen im Editor auf.

## License

MIT. Use in client stores and commercial themes.

---

<div align="center">
Made by <a href="https://genzlabs.de/en/">Genzlabs</a> · ⭐ Star the repo if a section made you a sale.
</div>
