# 🚀 Javid Akthar — Personal Portfolio

A dark, futuristic personal portfolio for **Muhammad Javid Akthar** —  
Mechanical & Manufacturing Engineering undergraduate at the University of Ruhuna, Sri Lanka, specializing in Automobile Engineering & Mechatronics. Layout inspired by the Awwwards-honored [Bazil portfolio](https://www.awwwards.com/sites/bazil-portfolio); motion & depth inspired by Linear / Vercel / Framer.

---

## ✨ Features

- **Dark futuristic theme** — graphite base (`#070B12`), electric-cyan accents, glassmorphism panels and glow
- **Three.js 3D background** — floating wireframe geometry + particle field with mouse parallax
- **Custom cursor** — ring + dot that expands and reads "OPEN" over project cards
- **Magnetic buttons**, **3D tilt project cards** with a mouse-following spotlight, and **dynamic cursor lighting**
- **Cinematic motion** — Lenis smooth scroll, GSAP ScrollTrigger reveals (fade + rise + blur), SplitType letter-by-letter headings
- **Page loader** with animated progress, **top scroll-progress bar**, **count-up stat counters**, and a **scroll-driven animated timeline**
- **All 14 real engineering projects** as a quick-glance grid — click any card for a full detail overlay with the complete write-up, tools, outcomes and links
- **9 full sections**: About · Work · Experience · Skills · Education & Certifications · Volunteering · Publications · Testimonial · Contact
- **Fully responsive** + honors `prefers-reduced-motion` (skips the heavy 3D/cursor effects) and falls back gracefully if a CDN library fails to load

---

## 🖥️ Running on Localhost

### Option A — Python (built-in, no install needed)

```bash
# Make sure you're inside the portfolio folder
cd javid-portfolio

# Python 3 (recommended)
python server.py

# Alternative: use the built-in module directly
python -m http.server 8080
```

Then open **http://localhost:8080** in your browser.

---

### Option B — Node.js (if you have it installed)

```bash
# Install serve globally (one-time)
npm install -g serve

# Run from inside the folder
cd javid-portfolio
serve . -p 8080
```

Then open **http://localhost:8080**.

---

### Option C — Just double-click

You can also just open `index.html` directly in any browser by double-clicking the file.  
(Some features like fonts may load slower without a server.)

---

## 📁 File Structure

```
javid-portfolio/
├── index.html      ← Main portfolio (all-in-one: HTML + CSS + JS)
├── server.py       ← Simple Python dev server
└── README.md       ← This file
```

---

## 🎨 Design System

Bazil-inspired black / white / warm-yellow palette on a near-black base (keeps the 3D/glow effects legible).

| Token | Value | Usage |
|-------|-------|-------|
| `--cyan` (accent) | `#ECD06F` | Primary accent, links, glow (Bazil yellow) |
| `--aqua` | `#F3E09A` | Light-yellow secondary, outline text |
| `--teal` | `#E6C24E` | Deep-yellow tertiary, gradients |
| `--ink` | `#f6f3ea` | Primary text (warm white) |
| `--ink-soft` | `#d3cdbe` | Secondary text |
| `--bg` | `#0c0c0b` | Page background (near-black) |
| `--bg-2` | `#151513` | Panels / overlay surface |
| `--glass` | `rgba(255,255,255,.045)` | Glassmorphism cards |
| Font: Display | Bricolage Grotesque | Headings, name, big type |
| Font: Body | DM Sans | Paragraphs |
| Font: Mono | JetBrains Mono | Labels, tags, dates, numbers |

---

## ✏️ Customization

All content lives in `index.html`. Search for these sections to update:

- **Contact links** — search for `linkedin.com/in/javidakthar` and `github.com/Javidcod`
- **Projects** — search for `const projects = [` (one JS object per project; the grid and the detail overlay both render from this array)
- **Experience timeline** — search for `<!-- ══ EXPERIENCE`
- **Skills** — search for `<!-- ══ SKILLS`

---

## 🔧 Built With

- Pure HTML5 / CSS3 / Vanilla JavaScript (custom cursor, magnetic buttons, 3D tilt, parallax, loader)
- [Three.js](https://threejs.org/) — animated 3D wireframe + particle background
- [Lenis](https://github.com/darkroomengineering/lenis) — smooth inertia scrolling
- [GSAP](https://gsap.com/) + ScrollTrigger — cinematic scroll animations, counters, timeline scrub
- [SplitType](https://github.com/lukePeavey/SplitType) — letter-by-letter heading reveals
- Google Fonts: [Bricolage Grotesque](https://fonts.google.com/specimen/Bricolage+Grotesque), [DM Sans](https://fonts.google.com/specimen/DM+Sans), [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono)
- No build tools — every library loads from a CDN `<script>` tag, just open and run.

---

*Designed and built for Muhammad Javid Akthar · 2025 · 🇱🇰*
