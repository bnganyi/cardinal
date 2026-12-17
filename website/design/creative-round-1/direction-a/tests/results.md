# Direction A checks

Headless Chromium with software GL, 2026-12-17. Lab checks only: no people, no real devices, no assistive technology.

**42 pass, 0 fail**

| Check | Result | Detail |
|---|---|---|
| T01 loads, WebGL2, no console errors | pass | gl=webgl2, errors=0, DOMContentLoaded 64 ms, first scene drawn at 229 ms (software GL) |
| T02 weight | pass | index.html 179 KB, gzip 110 KB; CSS+JS 45 KB of 450 budget; fonts 117 KB (base64 woff2); no network requests |
| T03 no external requests | pass | 0 non-file requests |
| T04 no horizontal scroll #/ 320px @100% | pass | scrollWidth 320 / viewport 320 |
| T04 no horizontal scroll #/ 320px @200% | pass | scrollWidth 320 / viewport 320 |
| T04 no horizontal scroll #/ 360px @100% | pass | scrollWidth 360 / viewport 360 |
| T04 no horizontal scroll #/ 360px @200% | pass | scrollWidth 360 / viewport 360 |
| T04 no horizontal scroll #/ 390px @100% | pass | scrollWidth 390 / viewport 390 |
| T04 no horizontal scroll #/ 390px @200% | pass | scrollWidth 390 / viewport 390 |
| T04 no horizontal scroll #/ 768px @100% | pass | scrollWidth 768 / viewport 768 |
| T04 no horizontal scroll #/ 768px @200% | pass | scrollWidth 768 / viewport 768 |
| T04 no horizontal scroll #/ 1024px @100% | pass | scrollWidth 1024 / viewport 1024 |
| T04 no horizontal scroll #/ 1440px @100% | pass | scrollWidth 1440 / viewport 1440 |
| T04 no horizontal scroll #/accord 320px @100% | pass | scrollWidth 320 / viewport 320 |
| T04 no horizontal scroll #/accord 320px @200% | pass | scrollWidth 320 / viewport 320 |
| T04 no horizontal scroll #/accord 360px @100% | pass | scrollWidth 360 / viewport 360 |
| T04 no horizontal scroll #/accord 360px @200% | pass | scrollWidth 360 / viewport 360 |
| T04 no horizontal scroll #/accord 390px @100% | pass | scrollWidth 390 / viewport 390 |
| T04 no horizontal scroll #/accord 390px @200% | pass | scrollWidth 390 / viewport 390 |
| T04 no horizontal scroll #/accord 768px @100% | pass | scrollWidth 768 / viewport 768 |
| T04 no horizontal scroll #/accord 768px @200% | pass | scrollWidth 768 / viewport 768 |
| T04 no horizontal scroll #/accord 1024px @100% | pass | scrollWidth 1024 / viewport 1024 |
| T04 no horizontal scroll #/accord 1440px @100% | pass | scrollWidth 1440 / viewport 1440 |
| T05 copy fidelity #/ | pass | 32 visible text blocks checked against content.json; unapproved: 0 |
| T06 no status/rollout wording #/ | pass | none of the scanned phrases present |
| T05 copy fidelity #/accord | pass | 24 visible text blocks checked against content.json; unapproved: 0 |
| T06 no status/rollout wording #/accord | pass | none of the scanned phrases present |
| T07 axe #/ 1440px | pass | 0 violations, 31 rules passed |
| T07 axe #/ 390px | pass | 0 violations, 31 rules passed |
| T07 axe #/accord 1440px | pass | 0 violations, 33 rules passed |
| T07 axe #/accord 390px | pass | 0 violations, 33 rules passed |
| T08 keyboard: tab order starts at skip link and every stop shows a 2px+ focus outline | pass | Skip to content > Cardinal > Products > Company > Contact > Explore products > Cardinal Accord > Talk to Cardinal > Cardinal > Products > Company > Contact |
| T09 Enter on the Accord card moves to the Accord page, veil removed, focus on heading | pass | {"route":"accord","veil":false,"hash":"#/accord","focus":"H1"} |
| T09b browser Back returns to home | pass | home |
| T10 reduced motion #/: composed static frame, no running animations, render loop idle | pass | running animations 0, offset words 0, painted samples 5183, frames in 1.5 s 0 |
| T10b reduced motion: no scroll hijack (scrollY follows the request) | pass | scrollY 1400 |
| T10 reduced motion #/accord: composed static frame, no running animations, render loop idle | pass | running animations 0, offset words 0, painted samples 2394, frames in 1.5 s 0 |
| T11 no-WebGL fallback paints the composition #/ | pass | mode 2d, painted samples 2746, errors 0 |
| T11 no-WebGL fallback paints the composition #/accord | pass | mode 2d, painted samples 2015, errors 0 |
| T12 render loop stops when the tab is hidden | pass | frames while hidden over 1.2 s: 0 (visible loop ran 1 in 1.2 s) |
| T13 only on-screen scenes are active | pass | visible targets at load: home:1 people:0 accord:0 connect:0 trade:0 procurement:0 about:0 accordHero:0 accordMid:0 closing:0 |
| T14 touch targets at least 24 CSS px (WCAG 2.2 AA minimum) | pass | all links/buttons >= 24 px |
