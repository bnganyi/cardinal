# Creative round 2: lab checks

97 pass, 0 fail. Headless Chromium with software WebGL; no people, no assistive technology, no other browsers.

| Group | Check | Result | Detail |
|---|---|---|---|
| build | single file size | pass | 212 KB |
| build | no network references | pass |  |
| build | script + style weight | pass | 53 KB source, budget 450 KB |
| b1 | no horizontal scroll desktop #/ | pass | 1440/1440 |
| b1 | copy fidelity desktop #/ | pass | 43 text nodes, all approved |
| b1 | all approved copy present desktop #/ | pass | 16 passages |
| b1 | axe desktop #/ | pass |  |
| b1 | no horizontal scroll desktop #/accord | pass | 1440/1440 |
| b1 | copy fidelity desktop #/accord | pass | 24 text nodes, all approved |
| b1 | all approved copy present desktop #/accord | pass | 8 passages |
| b1 | axe desktop #/accord | pass |  |
| b1 | no script errors desktop | pass |  |
| b1 | no horizontal scroll phone #/ | pass | 390/390 |
| b1 | copy fidelity phone #/ | pass | 38 text nodes, all approved |
| b1 | all approved copy present phone #/ | pass | 16 passages |
| b1 | axe phone #/ | pass |  |
| b1 | no horizontal scroll phone #/accord | pass | 390/390 |
| b1 | copy fidelity phone #/accord | pass | 24 text nodes, all approved |
| b1 | all approved copy present phone #/accord | pass | 8 passages |
| b1 | axe phone #/accord | pass |  |
| b1 | no script errors phone | pass |  |
| b2 | no horizontal scroll desktop #/ | pass | 1440/1440 |
| b2 | copy fidelity desktop #/ | pass | 43 text nodes, all approved |
| b2 | all approved copy present desktop #/ | pass | 16 passages |
| b2 | axe desktop #/ | pass |  |
| b2 | no script errors desktop | pass |  |
| b2 | no horizontal scroll phone #/ | pass | 390/390 |
| b2 | copy fidelity phone #/ | pass | 38 text nodes, all approved |
| b2 | all approved copy present phone #/ | pass | 16 passages |
| b2 | axe phone #/ | pass |  |
| b2 | no script errors phone | pass |  |
| b3 | no horizontal scroll desktop #/ | pass | 1440/1440 |
| b3 | copy fidelity desktop #/ | pass | 43 text nodes, all approved |
| b3 | all approved copy present desktop #/ | pass | 16 passages |
| b3 | axe desktop #/ | pass |  |
| b3 | no script errors desktop | pass |  |
| b3 | no horizontal scroll phone #/ | pass | 390/390 |
| b3 | copy fidelity phone #/ | pass | 38 text nodes, all approved |
| b3 | all approved copy present phone #/ | pass | 16 passages |
| b3 | axe phone #/ | pass |  |
| b3 | no script errors phone | pass |  |
| reflow | no horizontal scroll 320px #/ | pass | 320/320 |
| reflow | no horizontal scroll 320px #/accord | pass | 320/320 |
| reflow | no horizontal scroll 768px #/ | pass | 768/768 |
| reflow | no horizontal scroll 768px #/accord | pass | 768/768 |
| reflow | no horizontal scroll 1920px #/ | pass | 1920/1920 |
| reflow | no horizontal scroll 1920px #/accord | pass | 1920/1920 |
| reflow | no horizontal scroll 2560px #/ | pass | 2560/2560 |
| reflow | no horizontal scroll 2560px #/accord | pass | 2560/2560 |
| reflow | 200% text, no horizontal scroll #/ | pass | 640/640 |
| reflow | 200% text, no horizontal scroll #/accord | pass | 640/640 |
| reflow | Products menu sits inside the viewport at 320px | pass | 12/308/320 |
| reflow | Products menu sits inside the viewport at 390px | pass | 12/378/390 |
| reflow | Products menu sits inside the viewport at 1440px | pass | 863/1133/1440 |
| reduced motion | static composition: no pinned stage | pass | pin position relative |
| reduced motion | all five products visible as sections | pass | [["1",770],["1",770],["1",770],["1",770],["1",770]] |
| reduced motion | no running animations | pass | 0 running |
| reduced motion | axe | pass |  |
| reduced motion | no horizontal scroll | pass | 1440/1440 |
| reduced motion | no script errors | pass |  |
| no WebGL | composed 2D fallback renders the opening | pass | 2d |
| no WebGL | product choreography still works | pass |  |
| no WebGL | no script errors | pass |  |
| keyboard | first Tab stop is the skip link | pass | Skip to content |
| keyboard | Products menu opens with Enter and lists five equal links | pass | {"exp":"true","hid":false,"links":5} |
| keyboard | Escape closes the menu and returns focus to the button | pass | {"exp":"false","foc":"pbtn"} |
| navigation | Products menu jumps straight to Procurement | pass | k=4 hash #/p/procurement |
| navigation | index link reaches people | pass | [0,"people"] |
| navigation | index link reaches accord | pass | [1,"accord"] |
| navigation | index link reaches connect | pass | [2,"connect"] |
| navigation | index link reaches trade | pass | [3,"trade"] |
| navigation | index link reaches procurement | pass | [4,"procurement"] |
| history | product link opens the Accord page | pass | {"h":"#/accord","v":"accord","y":0} |
| history | Back returns to the same place on Home | pass | y 1279 -> 1279, k=1 |
| navigation | direct link to a later product lands on it | pass | [4,"procurement"] |
| structure | landmarks and one visible h1 | pass | {"main":true,"nav":true,"footer":true,"h1":1} |
| structure | no roadmap, status or readiness wording | pass | none |
| contrast | body text >= 4.5:1, large text >= 3:1 (opening 1440) | pass | body worst 14.20:1 (hero__lead); large worst 8.22:1 (hero__title); 5 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (opening b2 1440) | pass | body worst 5.59:1 (A); large worst 3.88:1 (hero__title); 5 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (opening b3 1440) | pass | body worst 10.49:1 (hero__lead); large worst 8.91:1 (hero__title); 5 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (opening b2 390) | pass | body worst 10.02:1 (plain); large worst 18.54:1 (hero__title); 5 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 0 1440) | pass | body worst 5.37:1 (ptext); large worst 5.36:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 1 1440) | pass | body worst 7.15:1 (A); large worst 7.34:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 2 1440) | pass | body worst 7.02:1 (A); large worst 7.02:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 3 1440) | pass | body worst 4.90:1 (ptext); large worst 4.83:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 4 1440) | pass | body worst 5.14:1 (pkind); large worst 5.00:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 0 390) | pass | body worst 5.42:1 (pkind); large worst 5.28:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 1 390) | pass | body worst 7.35:1 (pkind); large worst 7.30:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 2 390) | pass | body worst 6.90:1 (A); large worst 6.96:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 3 390) | pass | body worst 4.78:1 (pkind); large worst 4.76:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 4 390) | pass | body worst 4.99:1 (pkind); large worst 4.99:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (product 1 2560) | pass | body worst 7.30:1 (pkind); large worst 7.29:1 (pname); 11 boxes sampled |
| contrast | body text >= 4.5:1, large text >= 3:1 (Accord page 1440) | pass | body worst 5.14:1 (ekind); large worst 6.27:1 (atitle); 8 boxes sampled |
| performance | long tasks on load, 1x | pass | 2 tasks, longest 168 ms, total 226 ms |
| performance | long tasks while scrolling, 1x | pass | 0 tasks, longest 0 ms (software WebGL, indicative only) |
| performance | long tasks on load, 4x CPU throttle | pass | 3 tasks, longest 208 ms, total 420 ms |
| performance | long tasks while scrolling, 4x CPU throttle | pass | 3 tasks, longest 61 ms (software WebGL, indicative only) |
