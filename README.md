# Crypto Grants Worldwide

A searchable guide to crypto and blockchain startup funding worldwide (December 2026): ecosystem grants from layer-1 and layer-2 foundations, retroactive public-goods funding, accelerators, hackathons and government programs by region.

**View it:** https://labs.flugelsoft.com/Crypto-Grants-Worldwide/

Authors: [Kalyanjit Hatibaruah](https://linkedin.com/in/kalyanjit) / [Ron Hatibaruah](https://linkedin.com/in/ronhatibaruah)

Disclaimer: general information only, not financial, investment, legal or tax advice. Confirm current terms with each program before applying.

Copyright © 2026 Flugelsoft Labs. All rights reserved.

## Updating the data

All programs, deadlines and sources live in [`data.json`](data.json). The page reads it on load, so an update is a change to that file only:

- `deadlines`: dated cut-offs (`YYYY-MM-DD`). The "Closing soon" strip shows those in the next 120 days.
- `chains`, `retro`, `accel`, `hack`: one object per program, with `apply` (an https link) and `next` (next round or intake). Use `"rolling"` in `next` for programs that accept applications any time.
- `status`: `c` confirmed, `u` unclear, `p` paused (combine with `/`, e.g. `p/c`).
- `updated`: the date the data was last checked.
