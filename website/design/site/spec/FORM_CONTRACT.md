# FORM_CONTRACT

The enquiry form at `/contact` (reference: `#/contact`). **The reference build simulates delivery only**: nothing is sent, nothing leaves the page. This contract describes what Code must build and what the simulation stands in for. Copy is from `CRD-WEB-002` v0.5 unless marked **declared prototype text**.

## 1. Fields

| Field | `name` / id | Control | Label (approved) | Required | Notes |
|---|---|---|---|---|---|
| Topic | `topic` | `<select>`, visible and editable | Topic | yes (always has a value) | Options, in this order: People, Accord, Connect, Trade, Procurement, General enquiry. Values: `people`, `accord`, `connect`, `trade`, `procurement`, `general`. Preselected from the link; default `general`. |
| Name | `name` | text, `autocomplete="name"` | Your name | yes | Trimmed. |
| Email | `email` | `type=email`, `autocomplete="email"`, `inputmode="email"` | Email | yes | Trimmed; shape check only (see §2). |
| Organisation | `org` | text, `autocomplete="organization"` | Organisation or group (optional) | no | |
| Message | `message` | textarea | Message | yes | Trimmed. |
| (honeypot) | `website` | text, off-screen, `aria-hidden`, `tabindex=-1` | none | no | Spam control placeholder. A non-empty value is treated as spam: the receiving end answers “ok” and discards it (the visitor sees a normal confirmation). |

Under the fields, the approved notice: “Please leave out personal identification numbers, payroll details and payment references.” followed by the approved link “How we use your information” (to `/privacy`). Submit button: “Send enquiry”. The notice sits **before** the button so it is read before sending.

Length limits are not specified by Strategy; recommended server limits: name 120, email 254, organisation 160, message 4,000 characters (OPEN_DECISIONS.md #6).

## 2. Validation

Runs on submit only (no scolding while typing). The form uses `novalidate` so the messages are ours, not the browser’s.

| Condition | Message (inline, beside the field) | Source |
|---|---|---|
| Name empty | Enter your name. | **declared prototype text** |
| Email empty | Enter your email address. | **declared prototype text** |
| Email not `x@y.zz` (`/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/`) | Check the email address. | **declared prototype text** |
| Message empty | Write a short message. | **declared prototype text** |

When there are errors: the **summary** appears at the top of the form (`role="alert"`, focus moves to it) with the approved sentence “Complete the highlighted fields so we can reply.” and one button per problem (field label; activating it focuses the field). Each invalid field shows its message beside it, is marked `aria-invalid="true"`, and is highlighted. **Valid entries are kept.** Typing in a field clears that field’s error and removes its line from the summary; when none remain the summary hides.

## 3. States (state machine)

```
idle ──submit(invalid)──▶ idle (errors shown, summary focused)
idle ──submit(valid)────▶ sending ──ok────────▶ confirmed   (terminal, form hidden)
                                   ├─fail─────▶ notSent     (form editable again, retry allowed)
                                   └─unknown──▶ uncertain   (form editable again, retry allowed)
notSent / uncertain ──submit──▶ sending (same idempotency key)
```

| State | Approved message | Behaviour |
|---|---|---|
| missing | Complete the highlighted fields so we can reply. | see §2 |
| sending | Sending your enquiry… | Button disabled and `aria-disabled`, form `aria-busy`; **a second submit is ignored** (duplicate prevention #1). |
| confirmed (product) | We’ve received your enquiry about Cardinal {Product}. Our team will review your message and reply by email. | Form hidden; focus moves to the confirmation (`role="status"`); a way back to the originating page. |
| confirmed (general) | We’ve received your enquiry. Our team will review your message and reply by email. | as above |
| notSent | Your message wasn’t sent. Your answers are still here. Please try again. | Answers retained, button live. |
| uncertain | We couldn’t confirm whether your enquiry arrived. Your answers are still here. | Answers retained, button live; a retry reuses the same key (§5). |
| prototype notice | This is a demonstration. Nothing you enter will be sent. | Shown above the form in the study only; **remove at build**. |

`{Product}` uses the approved product name (“Cardinal Procurement”). The confirmation wording for a product appears only when the topic is a product; *General enquiry* gets the general sentence.

**“Confirmed” must mean durable acceptance.** The page may show the confirmation only after the receiving service has stored the enquiry (or queued it durably) and answered with success. Anything weaker (request sent, no answer, timeout) is **uncertain**, never confirmed. The sentence promises a reply by email, so the service must also create an item the team can see; if no one monitors the inbox yet, that promise is not yet true (OPEN_DECISIONS.md #4).

## 4. Payload (to the receiving service)

```json
{
  "topic": "Procurement | People | Accord | Connect | Trade | General enquiry",
  "topicKey": "procurement",
  "intent": "product | general",
  "name": "…",
  "email": "…",
  "organisation": "… or empty",
  "message": "…",
  "source": { "route": "contact", "from": "product page key or null" },
  "idempotencyKey": "uuid",
  "submittedAt": "ISO-8601 UTC",
  "website": ""
}
```

(The reference build sends `topic` as the display label and omits `topicKey`; production should send both.) `source.from` records which product page the visitor came from, so the team can see context; it is not shown to the visitor.

## 5. Idempotency, retry and duplicate prevention

1. The key is generated **once per enquiry** (`crypto.randomUUID()`), at first valid submit, and reused for every retry of that enquiry. It is cleared when the form is reset or after confirmation.
2. The service **stores the first record per key and answers success for repeats**, never creating a second record. The reference simulation does exactly this; the test “uncertain then retry: confirmed with a single record” proves the visitor’s retry cannot duplicate.
3. Client side: the button is disabled while sending, and a second submit while sending is ignored.
4. If the visitor edits the answers after an uncertain result and retries, the key is the same; the service keeps the **first stored** version unless Code decides to support updating by key (OPEN_DECISIONS.md #5).

## 6. Spam control and abuse (placeholders)

Honeypot as above. Production needs rate limiting per IP, a maximum payload size, and a decision on a challenge (none is assumed; an inaccessible CAPTCHA is not acceptable). Names of providers are not specified here (OPEN_DECISIONS.md #7).

## 7. Simulation (study only)

`?sim=ok` (default) · `?sim=fail` · `?sim=uncertain` (stores the record, loses the first reply) · `?sim=offline` (fails fast). Add `?review=1` to show a switcher. `window.__sim` exposes `mode`, `records`, `attempts` and `last` for tests. No network request is made in any mode.

## 8. Accessibility requirements (tested)

Labels are visible and programmatically associated; the topic control is a native `select`; errors are text, not colour alone; error summary has focus on arrival; sending/not-sent/uncertain states are announced (`role="status"`, polite); the confirmation takes focus; every control is reachable and operable by keyboard; tap targets are at least 44 px; axe reports no violations in any state at 320, 390 and 1440 px.
