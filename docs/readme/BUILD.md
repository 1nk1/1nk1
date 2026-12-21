# Rebuild the profile artwork

Run from the repository root with Python 3.14, Pillow 13.0.0, Fontconfig,
Geist Regular and Bold, and Geist Mono Regular installed locally.

```sh
python3 -B docs/readme/scripts/cards.py
python3 -B docs/readme/scripts/stack.py
python3 -B docs/readme/scripts/motion.py
```

The generators work offline. The particle seed is fixed. Font versions and
rendering libraries can affect the bytes. The SVG labels use local font
fallbacks. The PNGs are still frames for readers who prefer reduced motion.
The smaller layouts target viewports up to 600 CSS pixels wide.

Before updating the activity line, open the linked search signed out.
Count merged pull requests and distinct upstream repositories, then update
both numbers and the date together. Keep contribution links public.
