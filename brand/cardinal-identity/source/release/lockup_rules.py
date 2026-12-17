"""Which product lockup file to use, and what each file must contain.
One source for the guide, the adoption table, the checks and the boundary proofs.
Thresholds use the wordmark CAP HEIGHT in px (the height of the capital letters of CARDINAL), never the whole lockup height."""

LIFT_BELOW = 20      # first A uses the 4.5:1 crimson #CD5E74 below this cap height (reversed only; light surfaces keep #B51232)
REGULAR_BELOW = 12   # descriptor uses Sora Regular below this cap height
LOCKUP_MIN = 10      # below this, no lockup: the wordmark alone (80 px wide) or the product icon, with the name in Inter
HEADER_PREFERRED = 14

# (usage, surface) -> list of (min_cap_height_inclusive, slug), highest first
RULES = {
    ('full-colour', 'light'): [(REGULAR_BELOW, 'light'), (0, 'small-light')],
    ('full-colour', 'dark'):  [(LIFT_BELOW, 'reversed'), (REGULAR_BELOW, 'reversed-lifted'), (0, 'small-reversed')],
    ('operational', 'light'): [(REGULAR_BELOW, 'neutral-light'), (0, 'neutral-small-light')],
    ('operational', 'dark'):  [(REGULAR_BELOW, 'neutral-dark'), (0, 'neutral-small-dark')],
}

def choose(usage, surface, cap):
    for lo, slug in RULES[(usage, surface)]:
        if cap >= lo: return slug
    raise ValueError(cap)

# what each file must contain: (letter A fill, other letters fill, descriptor fill, descriptor weight)
# fills are symbolic: CRIM #B51232, DK #BE2E4B, LIFT #CD5E74, MID, WHITE, ACC (product accent on light), ACCD (product accent lifted to 4.5:1 on Midnight)
EXPECT = {
    'light':               ('CRIM', 'MID',   'ACC',  'Light'),
    'reversed':            ('DK',   'WHITE', 'ACCD', 'Light'),
    'reversed-lifted':     ('LIFT', 'WHITE', 'ACCD', 'Light'),
    'small-light':         ('CRIM', 'MID',   'ACC',  'Regular'),
    'small-reversed':      ('LIFT', 'WHITE', 'ACCD', 'Regular'),
    'neutral-light':       ('MID',  'MID',   'ACC',  'Light'),
    'neutral-dark':        ('WHITE', 'WHITE', 'ACCD', 'Light'),
    'neutral-small-light': ('MID',  'MID',   'ACC',  'Regular'),
    'neutral-small-dark':  ('WHITE', 'WHITE', 'ACCD', 'Regular'),
}
SURFACE_OF = {s: ('dark' if s in ('reversed', 'reversed-lifted', 'small-reversed', 'neutral-dark', 'neutral-small-dark') else 'light') for s in EXPECT}
