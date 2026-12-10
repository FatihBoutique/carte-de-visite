# Fatih Boutique V1.3 — Premium Corporate Edition
Extract the ZIP, open index.html for local visual testing. V1.2 is unchanged.

## Deployment
Set the permanent public HTTPS folder URL before programming NFC cards or distributing QR codes. Run `python configure.py https://YOUR-HOST/YOUR-FOLDER/` from this folder, then upload all files to GitHub Pages. This sets config.js and absolute Open Graph metadata for both profiles. No public URL was assumed. Without configuration the hosted profile URL is inferred; local file mode intentionally does not generate a public QR.

For offline testing, run `python -m http.server 8000` and open http://localhost:8000/gabio/. Wait for the service worker to install before disconnecting. First visit requires internet on public hosting. Browser storage may be cleared or evicted. External WhatsApp and social actions require connectivity. WhatsApp preview rendering depends on the platform crawler and cache.

## Changes
Premium navy/ivory CSS, locally bundled Lato and Noto Serif (available open-font alternatives to the proposed fonts), transparent logo assets derived from supplied flattened images, QR beside save button, local QR generation and PNG export, vCard with two emails and public URL, static per-profile sharing metadata, offline cache, reduced-motion support and responsive spacing. Original profiles, gallery, social links, and language preference retained. Logo transparency is approximate because the source has black artwork on a black background; inspect the result before publishing. QR library: Kazuhiko Arase, MIT, copyright notice in qr.js.

## Validation
JavaScript syntax and QR generation smoke test; actual browser layout, iPhone Safari, QR scanning, offline behavior, vCard import and WhatsApp previews still require end-to-end testing. No Supabase or new backend features.

## V1.3.1
Original supplied WebP artwork with backgrounds retained. Dark mode is default; the sun/moon toggle stores the preference locally across profiles on the same origin. Service worker cache version updated. V1.3 remains unchanged.

## V1.3.2
Larger transparent header artwork with light/dark variants, larger brand tiles, original artwork retained in tiles and panels. Compact height breakpoints; device testing required.

## V1.4
Executive horizontal layout, text-only 15px header, restored original monogram, unified actions, labeled copyable details, editorial gallery, matte dual themes and corporate footer. Uses existing bundled Editorial and Lato fonts. Mobile browser validation pending.

## V1.4.1 — Executive Silver
Neutral silver dark/light palettes, borderless language/theme controls, four-wave SVG, aligned buttons and tiles, refined portraits, contact details, collaborator and panels. Existing functionality and artwork retained. Browser and physical-device testing required.
