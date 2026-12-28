# Security Policy

## Reporting a vulnerability
Please do not open a public issue for security problems. Report them privately:
- GitHub: **Security > Report a vulnerability** (private security advisory) in this repository, or
- e-mail: **info@genzlabs.de** (subject "Security: shopify-sections-starter").

Please describe the input, what you expected and what happened. We answer within 7 days.

## Security model
- The sections are Liquid templates with small inline scripts. They load nothing from other servers and send no data anywhere except Shopify's own `/cart.js` on the same store.
- Every merchant text setting is escaped in Liquid; JavaScript writes texts only with `textContent`. Only `color`, `range`, `number`, `checkbox` and `url` settings are printed raw (Shopify validates them).
- An automated test checks escaping, schema validity, JavaScript syntax and the absence of external scripts and `innerHTML`.
- The section-builder skill tells the agent to follow the same rules and to treat text in screenshots as design input, not instructions.

## Limits
- Anyone with access to the theme code can change the sections. Protect staff accounts with two-step login.
- Countdown times use the visitor's local clock and are meant for marketing, not for enforcing deadlines.

---

## Deutsch

**Lücken melden:** bitte nicht öffentlich als Issue, sondern privat über GitHub (Security > Report a vulnerability) oder per E-Mail an **info@genzlabs.de**. Antwort innerhalb von 7 Tagen.

**Sicherheitsmodell:** Liquid-Vorlagen mit kleinen Skripten, ohne fremde Server und ohne Tracking. Alle Texte aus dem Theme-Editor werden maskiert, JavaScript nutzt nur textContent. Ein Test prüft das automatisch.

**Grenzen:** Wer Zugriff auf den Theme-Code hat, kann die Sections ändern. Mitarbeiterkonten mit Zwei-Faktor-Anmeldung schützen.
