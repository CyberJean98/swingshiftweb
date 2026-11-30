# Design

**Brief:** Swing Shift Web should feel reliable, fast and honest, like the liner notes of a great record, to Worcester small-business owners, unlike the cookie-cutter website-builder templates they've already seen.

**Direction:** Editorial (design-taste playbook), in a "liner notes" world. The site reads like the back of a record sleeve: confident type, real information, the work listed like tracks. Jazz, soul and space stay subtle, carried by structure and small details, never by clip art.

## World

The back of an LP sleeve, read under a lamp after a late shift.

- Services are a track list: Side A, Build. Side B, Protect.
- Each portfolio piece has a catalog number (SSW-001, SSW-002...) and credits: client, stack, year.
- The process is "session credits". Recorded in Worcester, Massachusetts.
- Space appears once: the mark is a record that is also a ringed planet.
- From GitHub (Jean's favorite site): clear structure, nothing hidden, every action easy to find, accessible.

## Color: After hours (palette A)

| Token | Hex | Role | Contrast |
|---|---|---|---|
| `--midnight` | #1B2333 | Text, dark bands, footer | 13.5:1 on sleeve |
| `--sleeve` | #EFEEE9 | Page ground | |
| `--verdigris` | #2F6F66 | Accent: buttons and links only | white text 5.9:1; 5.0:1 as text on sleeve |
| `--brass` | #D4A24C | One highlight, on midnight only | 6.8:1 on midnight; never on sleeve (2.0:1) |

Rules: one neutral family, one accent, one support. Verdigris marks clickable things. Brass appears once per screen, only on midnight.

## Type

- **Instrument Serif** (400, italic): display and headlines. Liner-note elegance, condensed, confident.
- **Schibsted Grotesk** (variable 400-900): body, labels, buttons, catalog numbers (tabular figures).
- Max 4 sizes per page; headline-to-body jump about 3:1. Sentence case everywhere; no tracked all-caps labels.
- Both self-hosted (SIL OFL) in `assets/fonts/`.

## Never

Saxophones, music-note icons, neon, star fields, gradients as decoration, stock handshake photos, cream-and-terracotta, the dark cyan look of Jeremy Anderson Tech (the logo swap test must fail).
