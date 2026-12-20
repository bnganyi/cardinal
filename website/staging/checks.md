# Cardinal staging site: lab checks

463 pass, 0 fail. Headless Chromium, software rendered; no people, no assistive technology, no other browsers.

| Check | Result | Detail |
|---|---|---|
| manifest records the copy source version and its sha256 | pass | v0.5 · 17 December 2026 · Founder-approved five-product development baseline df6220aaf704 |
| manifest lists every file with a hash; mode staging | pass | 181 files |
| every file in dist/ is in the manifest (except the manifest) | pass |  |
| page file exists and is a complete document / | pass | index.html |
| title and description exactly as the reference / | pass | Cardinal · Run with confidence. |
| canonical from SITE_URL / | pass | https://staging.example.invalid/ |
| noindex,nofollow meta (staging) / | pass |  |
| open graph and twitter tags; og:image exists at 1200x630 / | pass |  1200x630 |
| page file exists and is a complete document products/people/ | pass | products/people/index.html |
| title and description exactly as the reference products/people/ | pass | Cardinal People · Workforce management and payroll |
| canonical from SITE_URL products/people/ | pass | https://staging.example.invalid/products/people/ |
| noindex,nofollow meta (staging) products/people/ | pass |  |
| open graph and twitter tags; og:image exists at 1200x630 products/people/ | pass |  1200x630 |
| page file exists and is a complete document products/accord/ | pass | products/accord/index.html |
| title and description exactly as the reference products/accord/ | pass | Cardinal Accord · Financial services software |
| canonical from SITE_URL products/accord/ | pass | https://staging.example.invalid/products/accord/ |
| noindex,nofollow meta (staging) products/accord/ | pass |  |
| open graph and twitter tags; og:image exists at 1200x630 products/accord/ | pass |  1200x630 |
| page file exists and is a complete document products/connect/ | pass | products/connect/index.html |
| title and description exactly as the reference products/connect/ | pass | Cardinal Connect · Payments hub |
| canonical from SITE_URL products/connect/ | pass | https://staging.example.invalid/products/connect/ |
| noindex,nofollow meta (staging) products/connect/ | pass |  |
| open graph and twitter tags; og:image exists at 1200x630 products/connect/ | pass |  1200x630 |
| page file exists and is a complete document products/trade/ | pass | products/trade/index.html |
| title and description exactly as the reference products/trade/ | pass | Cardinal Trade · Commerce and distribution management |
| canonical from SITE_URL products/trade/ | pass | https://staging.example.invalid/products/trade/ |
| noindex,nofollow meta (staging) products/trade/ | pass |  |
| open graph and twitter tags; og:image exists at 1200x630 products/trade/ | pass |  1200x630 |
| page file exists and is a complete document products/procurement/ | pass | products/procurement/index.html |
| title and description exactly as the reference products/procurement/ | pass | Cardinal Procurement · Enterprise procurement and contracting |
| canonical from SITE_URL products/procurement/ | pass | https://staging.example.invalid/products/procurement/ |
| noindex,nofollow meta (staging) products/procurement/ | pass |  |
| open graph and twitter tags; og:image exists at 1200x630 products/procurement/ | pass |  1200x630 |
| page file exists and is a complete document contact/ | pass | contact/index.html |
| title and description exactly as the reference contact/ | pass | Talk to Cardinal · Cardinal |
| canonical from SITE_URL contact/ | pass | https://staging.example.invalid/contact/ |
| noindex,nofollow meta (staging) contact/ | pass |  |
| open graph and twitter tags; og:image exists at 1200x630 contact/ | pass |  1200x630 |
| page file exists and is a complete document privacy/ | pass | privacy/index.html |
| title and description exactly as the reference privacy/ | pass | How we use your information · Cardinal |
| canonical from SITE_URL privacy/ | pass | https://staging.example.invalid/privacy/ |
| noindex,nofollow meta (staging) privacy/ | pass |  |
| open graph and twitter tags; og:image exists at 1200x630 privacy/ | pass |  1200x630 |
| page file exists and is a complete document nowhere/ | pass | 404.html |
| title and description exactly as the reference nowhere/ | pass | Page not found · Cardinal |
| canonical from SITE_URL nowhere/ | pass | https://staging.example.invalid/ |
| noindex,nofollow meta (staging) nowhere/ | pass |  |
| unique titles and descriptions | pass |  |
| staging: robots.txt disallows all and has no Sitemap line | pass | "User-agent: *\nDisallow: /\n" |
| staging: _headers sets X-Robots-Tag noindex; hashed assets immutable; HTML no-cache | pass |  |
| sitemap.xml lists the eight pages | pass |  |
| every internal link and asset resolves to a file in dist/ | pass | 413 references |
| no third-party or external references, no analytics | pass |  |
| production: pages are indexable (no noindex), canonical from SITE_URL | pass |  |
| production: robots.txt allows all with a Sitemap line | pass | "User-agent: *\nAllow: /\n\nSitemap: https://www.example.com/sitemap.xml\n" |
| production: no demonstration notice, form posts to the endpoint without script | pass |  |
| production: 404 page stays noindex | pass |  |
| production build refuses to run without an endpoint (never a simulator) | pass |  |
| first load critical (HTML+CSS+JS+fonts+first plate) <= 350 KB, 390px / | pass | 109 KB over the network (compressed) |
| first view data <= 700 KB, 390px / | pass | 208 KB in all, 8 requests; JS 10 KB |
| plates load by need: 390px / fetches only its first plate(s) before scrolling | pass | hero-a-m-640.5b1cfc4a0d.avif hero-b-m-640.da7e3ff626.webp |
| plate format and width fit the screen, 390px / | pass |  |
| no failed requests and none to another origin, 390px / | pass |  |
| first load critical (HTML+CSS+JS+fonts+first plate) <= 350 KB, 390px /products/accord/ | pass | 93 KB over the network (compressed) |
| first view data <= 700 KB, 390px /products/accord/ | pass | 207 KB in all, 8 requests; JS 10 KB |
| plates load by need: 390px /products/accord/ fetches only its first plate(s) before scrolling | pass | accord-m-640.447dd902dd.avif accord-branch-m-420.a7a19360f8.avif |
| plate format and width fit the screen, 390px /products/accord/ | pass |  |
| no failed requests and none to another origin, 390px /products/accord/ | pass |  |
| first load critical (HTML+CSS+JS+fonts+first plate) <= 350 KB, 1440px / | pass | 133 KB over the network (compressed) |
| first view data <= 700 KB, 1440px / | pass | 283 KB in all, 8 requests; JS 10 KB |
| plates load by need: 1440px / fetches only its first plate(s) before scrolling | pass | hero-a-d-1920.b100b21359.avif hero-b-d-1920.1571054ff3.webp |
| plate format and width fit the screen, 1440px / | pass |  |
| no failed requests and none to another origin, 1440px / | pass |  |
| first load critical (HTML+CSS+JS+fonts+first plate) <= 350 KB, 1440px /products/accord/ | pass | 93 KB over the network (compressed) |
| first view data <= 700 KB, 1440px /products/accord/ | pass | 282 KB in all, 8 requests; JS 10 KB |
| plates load by need: 1440px /products/accord/ fetches only its first plate(s) before scrolling | pass | accord-d-1920.fce130bb4f.avif accord-branch-d-1440.a8f90305bd.avif |
| plate format and width fit the screen, 1440px /products/accord/ | pass |  |
| no failed requests and none to another origin, 1440px /products/accord/ | pass |  |
| JS off desktop /: HTTP status | pass | 200 |
| copy fidelity JS off desktop / | pass | 74 text nodes, all approved or declared |
| JS off desktop /: all approved copy present | pass | 21 strings |
| JS off desktop /: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /: axe (scripts blocked) | pass |  |
| JS off desktop /: every plate is a real image with alt text and loaded | pass | 7 images |
| JS off desktop /: nav and the five product names are real links | pass | {"hdr":["/#products","/#company","/contact/"],"cards":["/products/people/","/products/accord/","/products/connect/","/products/trade/","/products/procurement/"],"jump":5} |
| JS off desktop /: no empty form error row visible | pass |  |
| JS off desktop /products/people/: HTTP status | pass | 200 |
| copy fidelity JS off desktop /products/people/ | pass | 29 text nodes, all approved or declared |
| JS off desktop /products/people/: all approved copy present | pass | 14 strings |
| JS off desktop /products/people/: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /products/people/: axe (scripts blocked) | pass |  |
| JS off desktop /products/people/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off desktop /products/people/: no empty form error row visible | pass |  |
| JS off desktop /products/accord/: HTTP status | pass | 200 |
| copy fidelity JS off desktop /products/accord/ | pass | 30 text nodes, all approved or declared |
| JS off desktop /products/accord/: all approved copy present | pass | 15 strings |
| JS off desktop /products/accord/: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /products/accord/: axe (scripts blocked) | pass |  |
| JS off desktop /products/accord/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off desktop /products/accord/: no empty form error row visible | pass |  |
| JS off desktop /products/connect/: HTTP status | pass | 200 |
| copy fidelity JS off desktop /products/connect/ | pass | 32 text nodes, all approved or declared |
| JS off desktop /products/connect/: all approved copy present | pass | 15 strings |
| JS off desktop /products/connect/: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /products/connect/: axe (scripts blocked) | pass |  |
| JS off desktop /products/connect/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off desktop /products/connect/: no empty form error row visible | pass |  |
| JS off desktop /products/trade/: HTTP status | pass | 200 |
| copy fidelity JS off desktop /products/trade/ | pass | 31 text nodes, all approved or declared |
| JS off desktop /products/trade/: all approved copy present | pass | 14 strings |
| JS off desktop /products/trade/: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /products/trade/: axe (scripts blocked) | pass |  |
| JS off desktop /products/trade/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off desktop /products/trade/: no empty form error row visible | pass |  |
| JS off desktop /products/procurement/: HTTP status | pass | 200 |
| copy fidelity JS off desktop /products/procurement/ | pass | 32 text nodes, all approved or declared |
| JS off desktop /products/procurement/: all approved copy present | pass | 14 strings |
| JS off desktop /products/procurement/: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /products/procurement/: axe (scripts blocked) | pass |  |
| JS off desktop /products/procurement/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off desktop /products/procurement/: no empty form error row visible | pass |  |
| JS off desktop /contact/: HTTP status | pass | 200 |
| copy fidelity JS off desktop /contact/ | pass | 22 text nodes, all approved or declared |
| JS off desktop /contact/: all approved copy present | pass | 11 strings |
| JS off desktop /contact/: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /contact/: axe (scripts blocked) | pass |  |
| JS off desktop /contact/: a real labelled form; with no endpoint the button is off and a declared note says why | pass | {"form":true,"labels":true,"dis":true,"note":true} |
| JS off desktop /contact/: with no preselected product the Topic defaults to General enquiry (not the first product) | pass | general |
| JS off desktop /contact/: no empty form error row visible | pass |  |
| JS off desktop /privacy/: HTTP status | pass | 200 |
| copy fidelity JS off desktop /privacy/ | pass | 14 text nodes, all approved or declared |
| JS off desktop /privacy/: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /privacy/: axe (scripts blocked) | pass |  |
| JS off desktop /privacy/: no empty form error row visible | pass |  |
| JS off desktop /nowhere/: HTTP status | pass | 404 |
| copy fidelity JS off desktop /nowhere/ | pass | 10 text nodes, all approved or declared |
| JS off desktop /nowhere/: no horizontal scroll | pass | 1440/1440 |
| JS off desktop /nowhere/: axe (scripts blocked) | pass |  |
| JS off desktop /nowhere/: no empty form error row visible | pass |  |
| JS off phone /: HTTP status | pass | 200 |
| copy fidelity JS off phone / | pass | 74 text nodes, all approved or declared |
| JS off phone /: all approved copy present | pass | 21 strings |
| JS off phone /: no horizontal scroll | pass | 390/390 |
| JS off phone /: axe (scripts blocked) | pass |  |
| JS off phone /: every plate is a real image with alt text and loaded | pass | 7 images |
| JS off phone /: nav and the five product names are real links | pass | {"hdr":["/#products","/#company","/contact/"],"cards":["/products/people/","/products/accord/","/products/connect/","/products/trade/","/products/procurement/"],"jump":5} |
| JS off phone /: no empty form error row visible | pass |  |
| JS off phone /products/people/: HTTP status | pass | 200 |
| copy fidelity JS off phone /products/people/ | pass | 29 text nodes, all approved or declared |
| JS off phone /products/people/: all approved copy present | pass | 14 strings |
| JS off phone /products/people/: no horizontal scroll | pass | 390/390 |
| JS off phone /products/people/: axe (scripts blocked) | pass |  |
| JS off phone /products/people/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off phone /products/people/: no empty form error row visible | pass |  |
| JS off phone /products/accord/: HTTP status | pass | 200 |
| copy fidelity JS off phone /products/accord/ | pass | 30 text nodes, all approved or declared |
| JS off phone /products/accord/: all approved copy present | pass | 15 strings |
| JS off phone /products/accord/: no horizontal scroll | pass | 390/390 |
| JS off phone /products/accord/: axe (scripts blocked) | pass |  |
| JS off phone /products/accord/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off phone /products/accord/: no empty form error row visible | pass |  |
| JS off phone /products/connect/: HTTP status | pass | 200 |
| copy fidelity JS off phone /products/connect/ | pass | 32 text nodes, all approved or declared |
| JS off phone /products/connect/: all approved copy present | pass | 15 strings |
| JS off phone /products/connect/: no horizontal scroll | pass | 390/390 |
| JS off phone /products/connect/: axe (scripts blocked) | pass |  |
| JS off phone /products/connect/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off phone /products/connect/: no empty form error row visible | pass |  |
| JS off phone /products/trade/: HTTP status | pass | 200 |
| copy fidelity JS off phone /products/trade/ | pass | 31 text nodes, all approved or declared |
| JS off phone /products/trade/: all approved copy present | pass | 14 strings |
| JS off phone /products/trade/: no horizontal scroll | pass | 390/390 |
| JS off phone /products/trade/: axe (scripts blocked) | pass |  |
| JS off phone /products/trade/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off phone /products/trade/: no empty form error row visible | pass |  |
| JS off phone /products/procurement/: HTTP status | pass | 200 |
| copy fidelity JS off phone /products/procurement/ | pass | 32 text nodes, all approved or declared |
| JS off phone /products/procurement/: all approved copy present | pass | 14 strings |
| JS off phone /products/procurement/: no horizontal scroll | pass | 390/390 |
| JS off phone /products/procurement/: axe (scripts blocked) | pass |  |
| JS off phone /products/procurement/: every plate is a real image with alt text and loaded | pass | 2 images |
| JS off phone /products/procurement/: no empty form error row visible | pass |  |
| JS off phone /contact/: HTTP status | pass | 200 |
| copy fidelity JS off phone /contact/ | pass | 22 text nodes, all approved or declared |
| JS off phone /contact/: all approved copy present | pass | 11 strings |
| JS off phone /contact/: no horizontal scroll | pass | 390/390 |
| JS off phone /contact/: axe (scripts blocked) | pass |  |
| JS off phone /contact/: a real labelled form; with no endpoint the button is off and a declared note says why | pass | {"form":true,"labels":true,"dis":true,"note":true} |
| JS off phone /contact/: with no preselected product the Topic defaults to General enquiry (not the first product) | pass | general |
| JS off phone /contact/: no empty form error row visible | pass |  |
| JS off phone /privacy/: HTTP status | pass | 200 |
| copy fidelity JS off phone /privacy/ | pass | 14 text nodes, all approved or declared |
| JS off phone /privacy/: no horizontal scroll | pass | 390/390 |
| JS off phone /privacy/: axe (scripts blocked) | pass |  |
| JS off phone /privacy/: no empty form error row visible | pass |  |
| JS off phone /nowhere/: HTTP status | pass | 404 |
| copy fidelity JS off phone /nowhere/ | pass | 10 text nodes, all approved or declared |
| JS off phone /nowhere/: no horizontal scroll | pass | 390/390 |
| JS off phone /nowhere/: axe (scripts blocked) | pass |  |
| JS off phone /nowhere/: no empty form error row visible | pass |  |
| ids are unique at load | pass |  |
| ids are unique while a tile is in flight, with two pages in one document | pass |  |
| the product page tile keeps its glyph (procurement) | pass |  |
| a link click swaps the page without a full reload; URL, title and canonical follow | pass |  |
| no network request except same-origin GETs on load desktop / | pass | 8 requests |
| no horizontal scroll desktop / | pass | 1440/1440 |
| copy fidelity desktop / | pass | 84 text nodes, all approved or declared |
| all approved copy present desktop / | pass | 21 strings |
| axe desktop / | pass |  |
| no empty form error row visible before an error desktop / | pass |  |
| no script errors desktop / | pass |  |
| no network request except same-origin GETs on load desktop /products/people/ | pass | 8 requests |
| no horizontal scroll desktop /products/people/ | pass | 1440/1440 |
| copy fidelity desktop /products/people/ | pass | 29 text nodes, all approved or declared |
| all approved copy present desktop /products/people/ | pass | 14 strings |
| axe desktop /products/people/ | pass |  |
| no empty form error row visible before an error desktop /products/people/ | pass |  |
| no script errors desktop /products/people/ | pass |  |
| no network request except same-origin GETs on load desktop /products/accord/ | pass | 8 requests |
| no horizontal scroll desktop /products/accord/ | pass | 1440/1440 |
| copy fidelity desktop /products/accord/ | pass | 30 text nodes, all approved or declared |
| all approved copy present desktop /products/accord/ | pass | 15 strings |
| axe desktop /products/accord/ | pass |  |
| no empty form error row visible before an error desktop /products/accord/ | pass |  |
| no script errors desktop /products/accord/ | pass |  |
| no network request except same-origin GETs on load desktop /products/connect/ | pass | 8 requests |
| no horizontal scroll desktop /products/connect/ | pass | 1440/1440 |
| copy fidelity desktop /products/connect/ | pass | 32 text nodes, all approved or declared |
| all approved copy present desktop /products/connect/ | pass | 15 strings |
| axe desktop /products/connect/ | pass |  |
| no empty form error row visible before an error desktop /products/connect/ | pass |  |
| no script errors desktop /products/connect/ | pass |  |
| no network request except same-origin GETs on load desktop /products/trade/ | pass | 8 requests |
| no horizontal scroll desktop /products/trade/ | pass | 1440/1440 |
| copy fidelity desktop /products/trade/ | pass | 31 text nodes, all approved or declared |
| all approved copy present desktop /products/trade/ | pass | 14 strings |
| axe desktop /products/trade/ | pass |  |
| no empty form error row visible before an error desktop /products/trade/ | pass |  |
| no script errors desktop /products/trade/ | pass |  |
| no network request except same-origin GETs on load desktop /products/procurement/ | pass | 8 requests |
| no horizontal scroll desktop /products/procurement/ | pass | 1440/1440 |
| copy fidelity desktop /products/procurement/ | pass | 32 text nodes, all approved or declared |
| all approved copy present desktop /products/procurement/ | pass | 14 strings |
| axe desktop /products/procurement/ | pass |  |
| no empty form error row visible before an error desktop /products/procurement/ | pass |  |
| no script errors desktop /products/procurement/ | pass |  |
| no network request except same-origin GETs on load desktop /contact/ | pass | 6 requests |
| no horizontal scroll desktop /contact/ | pass | 1440/1440 |
| copy fidelity desktop /contact/ | pass | 21 text nodes, all approved or declared |
| all approved copy present desktop /contact/ | pass | 11 strings |
| axe desktop /contact/ | pass |  |
| no empty form error row visible before an error desktop /contact/ | pass |  |
| no script errors desktop /contact/ | pass |  |
| no network request except same-origin GETs on load desktop /privacy/ | pass | 6 requests |
| no horizontal scroll desktop /privacy/ | pass | 1440/1440 |
| copy fidelity desktop /privacy/ | pass | 14 text nodes, all approved or declared |
| axe desktop /privacy/ | pass |  |
| no empty form error row visible before an error desktop /privacy/ | pass |  |
| no script errors desktop /privacy/ | pass |  |
| no network request except same-origin GETs on load desktop /nowhere/ | pass | 6 requests |
| no horizontal scroll desktop /nowhere/ | pass | 1440/1440 |
| copy fidelity desktop /nowhere/ | pass | 10 text nodes, all approved or declared |
| axe desktop /nowhere/ | pass |  |
| no empty form error row visible before an error desktop /nowhere/ | pass |  |
| no script errors desktop /nowhere/ | pass |  |
| no network request except same-origin GETs on load phone / | pass | 8 requests |
| no horizontal scroll phone / | pass | 390/390 |
| copy fidelity phone / | pass | 79 text nodes, all approved or declared |
| all approved copy present phone / | pass | 21 strings |
| axe phone / | pass |  |
| no empty form error row visible before an error phone / | pass |  |
| no script errors phone / | pass |  |
| no network request except same-origin GETs on load phone /products/people/ | pass | 8 requests |
| no horizontal scroll phone /products/people/ | pass | 390/390 |
| copy fidelity phone /products/people/ | pass | 29 text nodes, all approved or declared |
| all approved copy present phone /products/people/ | pass | 14 strings |
| axe phone /products/people/ | pass |  |
| no empty form error row visible before an error phone /products/people/ | pass |  |
| no script errors phone /products/people/ | pass |  |
| no network request except same-origin GETs on load phone /products/accord/ | pass | 8 requests |
| no horizontal scroll phone /products/accord/ | pass | 390/390 |
| copy fidelity phone /products/accord/ | pass | 30 text nodes, all approved or declared |
| all approved copy present phone /products/accord/ | pass | 15 strings |
| axe phone /products/accord/ | pass |  |
| no empty form error row visible before an error phone /products/accord/ | pass |  |
| no script errors phone /products/accord/ | pass |  |
| no network request except same-origin GETs on load phone /products/connect/ | pass | 8 requests |
| no horizontal scroll phone /products/connect/ | pass | 390/390 |
| copy fidelity phone /products/connect/ | pass | 32 text nodes, all approved or declared |
| all approved copy present phone /products/connect/ | pass | 15 strings |
| axe phone /products/connect/ | pass |  |
| no empty form error row visible before an error phone /products/connect/ | pass |  |
| no script errors phone /products/connect/ | pass |  |
| no network request except same-origin GETs on load phone /products/trade/ | pass | 8 requests |
| no horizontal scroll phone /products/trade/ | pass | 390/390 |
| copy fidelity phone /products/trade/ | pass | 31 text nodes, all approved or declared |
| all approved copy present phone /products/trade/ | pass | 14 strings |
| axe phone /products/trade/ | pass |  |
| no empty form error row visible before an error phone /products/trade/ | pass |  |
| no script errors phone /products/trade/ | pass |  |
| no network request except same-origin GETs on load phone /products/procurement/ | pass | 8 requests |
| no horizontal scroll phone /products/procurement/ | pass | 390/390 |
| copy fidelity phone /products/procurement/ | pass | 32 text nodes, all approved or declared |
| all approved copy present phone /products/procurement/ | pass | 14 strings |
| axe phone /products/procurement/ | pass |  |
| no empty form error row visible before an error phone /products/procurement/ | pass |  |
| no script errors phone /products/procurement/ | pass |  |
| no network request except same-origin GETs on load phone /contact/ | pass | 6 requests |
| no horizontal scroll phone /contact/ | pass | 390/390 |
| copy fidelity phone /contact/ | pass | 21 text nodes, all approved or declared |
| all approved copy present phone /contact/ | pass | 11 strings |
| axe phone /contact/ | pass |  |
| no empty form error row visible before an error phone /contact/ | pass |  |
| no script errors phone /contact/ | pass |  |
| no network request except same-origin GETs on load phone /privacy/ | pass | 6 requests |
| no horizontal scroll phone /privacy/ | pass | 390/390 |
| copy fidelity phone /privacy/ | pass | 14 text nodes, all approved or declared |
| axe phone /privacy/ | pass |  |
| no empty form error row visible before an error phone /privacy/ | pass |  |
| no script errors phone /privacy/ | pass |  |
| no network request except same-origin GETs on load phone /nowhere/ | pass | 6 requests |
| no horizontal scroll phone /nowhere/ | pass | 390/390 |
| copy fidelity phone /nowhere/ | pass | 10 text nodes, all approved or declared |
| axe phone /nowhere/ | pass |  |
| no empty form error row visible before an error phone /nowhere/ | pass |  |
| no script errors phone /nowhere/ | pass |  |
| no network request except same-origin GETs on load narrow / | pass | 8 requests |
| no horizontal scroll narrow / | pass | 320/320 |
| no script errors narrow / | pass |  |
| no network request except same-origin GETs on load narrow /products/people/ | pass | 8 requests |
| no horizontal scroll narrow /products/people/ | pass | 320/320 |
| no script errors narrow /products/people/ | pass |  |
| no network request except same-origin GETs on load narrow /products/accord/ | pass | 8 requests |
| no horizontal scroll narrow /products/accord/ | pass | 320/320 |
| no script errors narrow /products/accord/ | pass |  |
| no network request except same-origin GETs on load narrow /products/connect/ | pass | 8 requests |
| no horizontal scroll narrow /products/connect/ | pass | 320/320 |
| no script errors narrow /products/connect/ | pass |  |
| no network request except same-origin GETs on load narrow /products/trade/ | pass | 8 requests |
| no horizontal scroll narrow /products/trade/ | pass | 320/320 |
| no script errors narrow /products/trade/ | pass |  |
| no network request except same-origin GETs on load narrow /products/procurement/ | pass | 8 requests |
| no horizontal scroll narrow /products/procurement/ | pass | 320/320 |
| no script errors narrow /products/procurement/ | pass |  |
| no network request except same-origin GETs on load narrow /contact/ | pass | 6 requests |
| no horizontal scroll narrow /contact/ | pass | 320/320 |
| no script errors narrow /contact/ | pass |  |
| no network request except same-origin GETs on load narrow /privacy/ | pass | 6 requests |
| no horizontal scroll narrow /privacy/ | pass | 320/320 |
| no script errors narrow /privacy/ | pass |  |
| no network request except same-origin GETs on load narrow /nowhere/ | pass | 6 requests |
| no horizontal scroll narrow /nowhere/ | pass | 320/320 |
| no script errors narrow /nowhere/ | pass |  |
| no horizontal scroll 1920 / | pass | 1920/1920 |
| no horizontal scroll 1920 /products/accord/ | pass | 1920/1920 |
| no horizontal scroll 1920 /contact/ | pass | 1920/1920 |
| no horizontal scroll 2560 / | pass | 2560/2560 |
| no horizontal scroll 2560 /products/accord/ | pass | 2560/2560 |
| no horizontal scroll 2560 /contact/ | pass | 2560/2560 |
| 200% text, no horizontal scroll 390 / | pass | 390/390 |
| 200% text, no horizontal scroll 390 /products/people/ | pass | 390/390 |
| 200% text, no horizontal scroll 390 /products/accord/ | pass | 390/390 |
| 200% text, no horizontal scroll 390 /products/connect/ | pass | 390/390 |
| 200% text, no horizontal scroll 390 /products/trade/ | pass | 390/390 |
| 200% text, no horizontal scroll 390 /products/procurement/ | pass | 390/390 |
| 200% text, no horizontal scroll 390 /contact/ | pass | 390/390 |
| 200% text, no horizontal scroll 390 /privacy/ | pass | 390/390 |
| 200% text, no horizontal scroll 390 /nowhere/ | pass | 390/390 |
| 200% text, no horizontal scroll 320 / | pass | 320/320 |
| 200% text, no horizontal scroll 320 /products/people/ | pass | 320/320 |
| 200% text, no horizontal scroll 320 /products/accord/ | pass | 320/320 |
| 200% text, no horizontal scroll 320 /products/connect/ | pass | 320/320 |
| 200% text, no horizontal scroll 320 /products/trade/ | pass | 320/320 |
| 200% text, no horizontal scroll 320 /products/procurement/ | pass | 320/320 |
| 200% text, no horizontal scroll 320 /contact/ | pass | 320/320 |
| 200% text, no horizontal scroll 320 /privacy/ | pass | 320/320 |
| 200% text, no horizontal scroll 320 /nowhere/ | pass | 320/320 |
| Contact opens with the product topic preselected and visible | pass |  |
| the demonstration notice is shown (staging, simulator) | pass |  |
| Back link names the originating product | pass |  |
| no empty form error row before an error | pass |  |
| missing details: focus moves to the error summary | pass |  |
| missing details: inline errors beside the empty fields only | pass |  |
| missing details: exactly the empty fields show an error row | pass |  |
| missing details: valid entry retained | pass |  |
| copy fidelity form: missing details | pass | 26 text nodes, all approved or declared |
| axe form: missing details | pass |  |
| invalid email gets its own message | pass |  |
| fixing a field hides its error row again (no empty row left visible) | pass |  |
| sending: duplicate submit is disabled | pass |  |
| copy fidelity form: sending | pass | 22 text nodes, all approved or declared |
| axe form: sending | pass |  |
| confirmed: one simulated record after a double click | pass |  |
| simulator makes no network request (no POST, nothing but page assets) | pass | 2 requests after load |
| confirmed: message names the product | pass | We’ve received your enquiry about Cardinal Procurement. Our team will review your message and reply by email.Cardinal Procurement |
| copy fidelity form: confirmed | pass | 14 text nodes, all approved or declared |
| axe form: confirmed | pass |  |
| confirmed: focus on the confirmation | pass |  |
| state fail: approved message, answers retained, retry available | pass | Your message wasn’t sent. Your answers are still here. Please try again. |
| copy fidelity form: fail | pass | 22 text nodes, all approved or declared |
| axe form: fail | pass |  |
| state uncertain: approved message, answers retained, retry available | pass | We couldn’t confirm whether your enquiry arrived. Your answers are still here. |
| copy fidelity form: uncertain | pass | 22 text nodes, all approved or declared |
| axe form: uncertain | pass |  |
| uncertain then retry: confirmed with a single record (idempotent) | pass |  |
| state offline: approved message, answers retained, retry available | pass | Your message wasn’t sent. Your answers are still here. Please try again. |
| copy fidelity form: offline | pass | 22 text nodes, all approved or declared |
| axe form: offline | pass |  |
| general version omits "about [product]" | pass |  |
| endpoint build: no demonstration notice, because the form really sends | pass |  |
| endpoint: confirmed is NOT shown while the request is pending; the button is locked | pass |  |
| endpoint: exactly one request for a double click; Idempotency-Key header equals the body key; JSON; no cookies sent | pass | 1 request(s) |
| endpoint: confirmed only after the service said accepted:true (201) | pass |  |
| endpoint: payload carries topic, topicKey, intent, source and an ISO timestamp | pass |  |
| endpoint: a 503 after storing shows "delivery uncertain", never confirmed; answers kept | pass |  |
| endpoint: retry reuses the same idempotency key; the service holds one record; then confirmed | pass |  |
| endpoint: a 200 that is not {"accepted":true} (e.g. a proxy page) is uncertain, not confirmed | pass |  |
| endpoint: a 4xx refusal shows "not sent" with answers kept and retry available | pass |  |
| endpoint: a dropped connection is uncertain, never confirmed | pass |  |
| endpoint build without script: the form posts natively to the endpoint, button enabled | pass | {"m":"post","a":"http://127.0.0.1:4174/enquiry","dis":false,"names":"topic,name,email,org,message,website"} |
| JS navigation: titles and descriptions follow every route and equal the static pages | pass |  |
| focus lands on the new page heading after every route change | pass | products/people/=H1; products/accord/=H1; products/connect/=H1; products/trade/=H1; products/procurement/=H1; contact/=H1; privacy/=H1 |
| "Company" from a product page lands on About Cardinal on Home, heading focused | pass | {"r":"home","y":6025,"top":0.015625,"f":"H2:About Cardinal"} |
| "Products" from another page lands on Our products on Home | pass | {"r":"home","top":0} |
| Back restores the product page and its scroll position | pass | {"r":"product:trade","y":700} |
| Forward returns to Home at Our products | pass |  |
| unknown address: the server answers 404 and the page shows "Page not found" | pass |  |
| a path without its trailing slash is redirected by the host to the folder | pass | http://127.0.0.1:4173/contact/ |
| an internal link to an unknown address is not intercepted (real navigation, real 404) | pass |  |
| reduced motion: no running animations / | pass | 0 running |
| reduced motion: no running animations /products/trade/ | pass | 0 running |
| reduced motion: no running animations /contact/ | pass | 0 running |
| reduced motion: every product card carries its own image | pass |  |
| reduced motion: product page opens at once | pass |  |
| first Tab stop is the skip link | pass | Skip to content |
| the skip link moves focus to the main content | pass |  |
| landmarks and a single visible h1 (home) | pass | {"main":true,"nav":3,"footer":true,"h1":1} |
| form is completable and submittable by keyboard alone | pass |  |
| journey procurement: the list jumps to the product | pass |  |
| journey procurement: the page opens | pass |  |
| journey procurement: the enquiry has procurement selected | pass |  |
| journey procurement: error recovery keeps the entry and shows the summary | pass |  |
| journey procurement: confirmed | pass |  |
| journey procurement: returns to the same product page | pass |  |
| journey procurement: Back returns to Home on the same product | pass | {"r":"home","a":4} |
| journey accord: the list jumps to the product | pass |  |
| journey accord: the page opens | pass |  |
| journey accord: the enquiry has accord selected | pass |  |
| journey accord: error recovery keeps the entry and shows the summary | pass |  |
| journey accord: confirmed | pass |  |
| journey accord: returns to the same product page | pass |  |
| journey accord: Back returns to Home on the same product | pass | {"r":"home","a":1} |
| direct landing on a product page: Ask opens Contact with the product selected and a way back | pass |  |
| direct landing: Back returns to the product page | pass |  |
| deep link /products/people/ | pass | Make the investment in your workforce count. |
| deep link /products/accord/ | pass | From pooled savings to shared financial infrastructure. |
| deep link /products/connect/ | pass | One place to manage the work behind every payment. |
| deep link /products/trade/ | pass | Know what you can promise. Deliver what you’ve sold. |
| deep link /products/procurement/ | pass | Keep the award decision connected to what the supplier delivers. |
| Talk to Cardinal opens Contact with General enquiry | pass |  |
| opening: nothing is inert at 250 ms (pointer events on) | pass | {"pe":"auto,auto,auto"} |
| opening: "Explore products" works at ~300 ms | pass |  |
| opening: header navigation works from the keyboard at ~300 ms | pass | contact |
