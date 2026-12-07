# Charter

At most 5 surfaces for v1. Any surface added later needs a charter amendment.
Brief and G1 (approved 2026-12-06, Phase 0 only): https://claude.ai/artifact/3T1mAGD5bQkq5hNGG7XCV6
and `doctrine/decisions/2026-12-06-troupe-g1.md` in the Agentique repo.

| Surface | Why | Justifying user event | Kill date |
|---|---|---|---|
| Desktop app (Windows): on/off, cast, Tune, Listen, disclosure, Shield (`app/`) | the one unit of value needs a local engine feeding a virtual microphone | `persona_on_air` | 2027-01-13 |
| Cast catalogue: recipe-only personas, signed downloads (signing in Phase 1) | personas are the product, and the clone guard needs provenance | `persona_installed` | 2027-01-13 |
| Web audition page and alpha download (`/`, with `/privacy.html`) | hear the cast before installing; read what is and is not collected | `audition_played` | 2027-01-13 |
| Pay-what-you-want link (Phase 0), licence activation (Phase 1) | prove that some strangers pay anything | provider orders | 2027-01-13 |
| Disclosure kit: first-run pledge, spoken on-air ident (Phase 0); Rich Presence, OBS overlay, Table mode (Phase 1) | the values case rests on disclosure the other party can perceive | `ident_played` | 2027-01-13 |

## Kill criteria

Aggregate counts in D1 (`/e`'s `event_counts`), plus payment-provider orders; nothing per person.

- 2027-01-13 (30 days after the alpha goes live; moves with the live date): fewer than 25 `persona_on_air` in total, or fewer than 5 pay-what-you-want payments (provider dashboard).
- Any time: one verified report of Troupe used in fraud or non-consensual impersonation that the guard and disclosure did not deter triggers a postmortem and a G4 vote.

Reading the counts: every count is capped by its daily ceiling, and an app-sent one can be inflated by anyone who posts to `/e`. So the G4 packet shows each count's day-level spikes next to the totals, and a total carried by a spike is read as suspect, not as progress.

## Clone guard (founder ruling, 2026-12-06)

"On values,100% should be a clone guard in place. Only synthetic personas allowed." No surface trains on, imports or matches a real person's voice: no model loader, no persona editor, personas built only from recipes of Kokoro voice packs.

## Not in v1

- Our own virtual audio driver (VB-Cable stays a guided user install).
- CPU personas, the public watermark detector, Steam, macOS and Linux (Phase 2).
- Any persona editor or import path (it would be an import path in disguise).
- Accounts for the free core; a soundboard; a mobile app; subscriptions.
- Any LLM feature (it needs a charter amendment and the plugin's free-provider add-on).

## Workflows: 3 (gate, verify-production, branch-prune)
