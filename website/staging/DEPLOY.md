# Deploying the Cardinal staging site

The build writes plain static files to `dist/`. Any host that can serve files can serve it. **Nothing has been deployed**, and production mode is for later.

## 1. Build

```bash
cd website/staging
python3 build.py                       # staging, simulator form, placeholder host
```

Settings (flag or environment variable; the flag wins):

| Setting | Flag / variable | Default | Meaning |
|---|---|---|---|
| Mode | `--mode` / `SITE_MODE` | `staging` | `staging`: private, `noindex`, robots disallow all, demonstration notice. `production`: indexable, robots allow with a Sitemap line, no notice. |
| Site URL | `--site-url` / `SITE_URL` | `https://staging.example.invalid` | Absolute base for canonical, Open Graph and Twitter URLs and the sitemap. No trailing slash. |
| Form endpoint | `--form-endpoint` / `FORM_ENDPOINT` | unset | Unset: the form is the simulator and makes no network request. Set: the form posts there (see section 6). Production mode refuses to build without it. |
| Output | `--out` / `OUT_DIR` | `./dist` | Where the files go (deleted and rewritten each build). |

Example for the real staging host (still private, still simulator): `SITE_URL=https://staging.cardinal.example python3 build.py`.

## 2. What is in `dist/`

```
index.html  products/<key>/index.html  contact/index.html  privacy/index.html  404.html   one complete file per page, clean URLs
assets/…    hashed names (app.<hash>.css, app.<hash>.js, fonts/, img/, og/, grain)             cache for a year
robots.txt  sitemap.xml  _headers  build-manifest.json
```

`build-manifest.json` records the copy source file, its version line and sha256, the settings, tool versions, and a sha256 for every file.

## 3. Headers every host should send

| Path | Header |
|---|---|
| everything (staging) | `X-Robots-Tag: noindex, nofollow` (the pages also carry the meta tag) |
| everything | `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin` |
| `/assets/*` | `Cache-Control: public, max-age=31536000, immutable` (file names carry a content hash) |
| HTML, `robots.txt`, `sitemap.xml` | `Cache-Control: no-cache` |
| unknown paths | the host must answer with `404.html` and **HTTP 404** |
| `/products/accord` (no slash) | a 301 to `/products/accord/` (every static host does this for folders) |

`dist/_headers` carries these in the Netlify and Cloudflare Pages format.

## 4. Staging must also be access controlled

`noindex`, `robots.txt` and `X-Robots-Tag` keep well-behaved search engines out. They do **not** make a site private: anyone with the address can read it. Put the staging host behind basic authentication, an IP allowlist, or the host's access product (Cloudflare Access, Netlify password protection). Do this before the address is shared.

## 5. Examples

### Plain nginx

```nginx
server {
    listen 443 ssl http2;
    server_name staging.cardinal.example;           # placeholder
    root /var/www/cardinal-staging;                 # contents of dist/
    index index.html;

    auth_basic "Cardinal staging";                  # or: allow 203.0.113.0/24; deny all;
    auth_basic_user_file /etc/nginx/cardinal.htpasswd;

    add_header X-Robots-Tag "noindex, nofollow" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    gzip on; gzip_types text/css application/javascript application/json image/svg+xml application/xml;
    types { image/avif avif; }                      # if your mime.types is old

    location /assets/ {                             # add_header in a location replaces the server-level ones: repeat them
        add_header Cache-Control "public, max-age=31536000, immutable";
        add_header X-Robots-Tag "noindex, nofollow" always;
        add_header X-Content-Type-Options "nosniff" always;
        try_files $uri =404;
    }
    location ~ ^/_ { return 404; }                  # _headers and the like are not content
    location / {
        add_header Cache-Control "no-cache";
        add_header X-Robots-Tag "noindex, nofollow" always;
        add_header X-Content-Type-Options "nosniff" always;
        try_files $uri $uri/index.html =404;        # no history fallback: a missing page is a 404
    }
    error_page 404 /404.html;
    location = /404.html { internal; }
}
```

### S3 and a CDN (CloudFront shown; the same ideas apply elsewhere)

1. `aws s3 sync dist/ s3://BUCKET/ --delete --exclude "assets/*" --cache-control "no-cache"` then `aws s3 sync dist/assets/ s3://BUCKET/assets/ --cache-control "public, max-age=31536000, immutable"`. Set `Content-Type` correctly (`.avif` is `image/avif`; the CLI guesses from the extension).
2. Keep the bucket private and serve through CloudFront with Origin Access Control.
3. S3 does not turn `/contact/` into `contact/index.html`. Use a CloudFront Function on viewer-request that appends `index.html` to URIs ending in `/` (and redirects `/contact` to `/contact/`). Do not use a "custom error response 404 -> /index.html 200": the pages are independent and unknown addresses must stay 404.
4. Custom error response: 404 -> `/404.html`, **response code 404**.
5. Response headers policy: add `X-Robots-Tag: noindex, nofollow` (staging), `X-Content-Type-Options`, `Referrer-Policy`.
6. Access control for staging: a CloudFront Function checking basic auth, or restrict to an IP allowlist with AWS WAF.

### Netlify or Cloudflare Pages

Publish directory `website/staging/dist`; no build command if you commit `dist/`, otherwise `python3 website/staging/build.py` (needs Python 3.11+ with `pip install -r website/staging/requirements.txt`). `_headers` in `dist/` is picked up as is. `404.html` is served with status 404 automatically. No `_redirects` file is needed. Turn on the host's password protection or access policy for staging. Leave "pretty URLs" on.

## 6. The enquiry service

The site and the service are independent. The site only needs an HTTPS URL.

* Set it at build time: `FORM_ENDPOINT=https://forms.example/enquiry python3 build.py`. It is unset in the repository.
* With script: one `POST` of JSON per submit, with `Idempotency-Key: <uuid>` (also in the body as `idempotencyKey`), `credentials: omit`, no redirects followed, 20 s timeout. The service must answer CORS preflight for `Content-Type` and `Idempotency-Key` from the site origin.
* The page shows "confirmed" only for a `200`/`201`/`202` whose JSON body is `{"accepted": true}`, returned after the enquiry is stored or durably queued. A repeat of the same key must answer success without creating a second record. Any other `2xx`, a `5xx`, a `408`, a timeout or a lost connection shows "delivery uncertain" (answers kept, retry reuses the key). Other `4xx` shows "not sent".
* Without script (and with an endpoint) the form posts natively as `application/x-www-form-urlencoded` with the same field names (`topic`, `name`, `email`, `org`, `message`, `website`), with no idempotency key and no confirmation page of ours: the service should de-duplicate itself and redirect to a page it controls.
* Spam control: `website` is a honeypot. Rate limiting and any challenge belong to the service (open decision, `FORM_CONTRACT` section 6).
* Strategy still decides the monitored destination, the responsible person and what "confirmed" promises. The build does not wait for that.

## 7. Switching to production later (not now)

```bash
SITE_MODE=production SITE_URL=https://www.cardinal.example FORM_ENDPOINT=https://forms.example/enquiry python3 build.py --out dist-production
```

Production mode drops `noindex` (pages say `index, follow`; `404.html` stays `noindex`), writes `robots.txt` with `Allow: /` and a `Sitemap:` line, omits `X-Robots-Tag`, removes the demonstration notice and its text from the page data, and refuses to build without a real `SITE_URL` and an endpoint. Before launch: Privacy wording (currently five placeholders), a favicon, final photography (the plates are rendered placeholders), the Strategy decisions in `website/design/site/spec/OPEN_DECISIONS.md`, the device and assistive-technology testing in `DESIGN_SPEC` section 8, and the host-level checks above.
