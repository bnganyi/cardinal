# Cardinal website: creative round 1

Three independent creative directions for the corporate website, built from the same approved copy (CRD-WEB-002 v0.5, word for word, see `shared/content.json`). Each is one self-contained `index.html` with a homepage (`index.html`) and the Accord product page (`index.html#/accord`), a designed phone layout, working motion and a reduced-motion alternative. Round 3 (`../round-3/`) stays as the content baseline; its demonstrations are set aside here.

| | Open this | Read this |
|---|---|---|
| A Precision engineering | [direction-a/index.html](direction-a/index.html) | [README](direction-a/README.md) |
| B African enterprise | [direction-b/index.html](direction-b/index.html) | [README](direction-b/README.md) |
| C Connected intelligence | [direction-c/index.html](direction-c/index.html) | [README](direction-c/README.md) |

`tests/check.js` runs the same lab checks over all three (approved-copy fidelity, axe, reflow 320 to 1440, reduced motion, landmarks, skip link). Results: `checks.md`. Each direction also has its own tests and screenshots (JPEG, thinned from PNG). Lab checks only: no people, no assistive technology, headless Chromium, software rendering.
