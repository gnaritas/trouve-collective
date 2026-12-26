# DEPLOY — trouve-collective (Trouvé Collective, Tryon NC)

Built + deployed 2026-12-26 (card t_c394976a). Vintage/home-goods storefront + interior-design office.
Founder-rate T1 prospect; **pitch ON HOLD — photos-first gate (GBP 0 own photos; shop opened 2026-12-24)**.

## Topology
- Repo: github.com/gnaritas/trouve-collective (public, ssh remote, no secrets) — commits: beade52 build, then sweep-fix commit
- Railway: workspace "Ramon Leon's Projects", project **onsmalltalk-fleet-2** `604a72a9-09eb-4169-920d-e64619651640`, service `trouve-collective` id `46fcb6fb-ee68-45e0-b54b-d5cfb7c9622f` (serviceCreate via backboard GraphQL — CLI has no create)
- Service domain id `3f2f9e8c-41ae-4214-a2fa-8f2ee8dd5b1d`, origin host `https://trouve-collective-demo.up.railway.app` (generate flow via `railway domain` after manual config.json link entry — `railway link` is account-scoped and Unauthorized on the workspace token; customDomainCreate path was tried first and minted a manual-DNS domain stuck in VALIDATING_OWNERSHIP — deleted, generate flow auto-verifies up.railway.app hosts)
- White-label demo: `https://trouve-collective.onsmalltalk.com` via wildcard router (NO per-slug domain, NO CF record) — map.json entry added 2026-12-26, commit `32768c6` (sole-add regen vs HEAD, walk fully verified, 192→193), router redeploy `2aae8892-127f-4428-8637-3443c88067e8`, healthz `{"ok":true,"mapped":193}`
- Railway deployments: `ff176a5b` initial up (REMOVED/superseded) → `4c4059bc` BREVO_API_KEY var redeploy (REMOVED) → `3810d60a-3b61-44cd-9297-0545e482b290` sweep-fix **CURRENT/SUCCESS**
- Railpack pin present (`railpack.json`, provider node, startCommand node server.js) — node-serving proven, Caddy staticfile hijack avoided

## Env
- `BREVO_API_KEY` set via `railway variable set --stdin` from `~/.hermes/secrets/brevo_smtp_key.txt` (xkeysib-onward extraction; auto-triggered redeploy)

## Proofs (all on CURRENT container 3810d60a)
- `_verify.py` PASS: 9 pages, 0 fails, max page weight 19.5 KB
- /healthz 200 `{"ok":true,"site":"trouve-collective"}`; `x-robots-tag: noindex, nofollow` header; `/open?t=*` 200 image/gif (42B canonical constant) with canon-shaped OPEN log line (raw-token server.js, no req.query trap)
- Pages walk: / /services /vintage-home-goods-tryon-nc /interior-design-tryon-nc /about /contact /privacy 200 text/html; /404 404; /thanks 200
- Form relay: POST /contact → 303 → /thanks (Brevo accepted; MAILSENT proven); local smoke OPEN/CLICK/CONTACT lines verified
- Wildcard subdomain walk: https://trouve-collective.onsmalltalk.com/ 200 (title correct), /open 200 image/gif
- Render sweep: 16/16 DOM gates PASS (8 pages × 1280/390, overflow 0, console clean, map iframes attached); defects found+fixed: (1) 4-col grid left 2 empty cells → minmax(300px) 3×2, (2) header `.bar` + `footer.foot .cols` padding shorthands crushed `.wrap` horizontal padding → padding-block; post-fix re-sweep PASS + brand/foot left=22px @390
- Vision (4 calls, ≤5 budget): final desktop CLEAN, final mobile CLEAN (both prior defects confirmed fixed)
- Shots: shots/ (27 PNGs, pre-fix + post-fix)

## Photos-first (HOLD)
GBP harvest 2026-12-26: `photos/photos_receipt.json` count=0 (fid `0x8859d9ca925648bd:0x67050f26ea9de534`, matched name+addr, listing has 0 photos — shop opened 12-24). FB Birdhouseid page: timeline gated, no Trouvé content visible. No Trouvé-specific FB/IG page. TDB press photo = third-party (Storme Smith), interior only, no address — not a listing photo. **Pitch HOLD per photos-first ruling: <3 own photos = never send, never substitute stock.** Re-check 2027-01-02 08:13 shop-local (card parked): re-harvest GBP; ≥3 → vision-check signage → inject (shop_photos_inject.py) → send; still 0 → re-park +7d (max 2 re-parks) then gallery card needs_input.

## Address note (90 vs 98)
TDB article prints "90 N. Trade St" (×3); GBP listing (shop's own, re-verified 12-26) = **98 N Trade St, Tryon, NC 28782**. Card reconciliation rule = GBP + store photos; press photo interior-only (silent). Site prints 98 (GBP — what customers find on Maps); flagged for owner confirmation at first contact. Pitch body avoids the street number entirely.

## Ledger
- lane.db: deploys row (project/service/gh/origin/built/demo_url) + services row via sites_agency_state.py; export 193 slugs, verify IDENTICAL ×5 rc=0
- shop_tz seeded: America/New_York (source: verified street address); tz check IN-window at build time
- Registry: 0 hits both owner emails (birdhouseid@gmail.com, kristin@birdhouseinteriordesign.com) + 0 'trouve' stem hits at scan; re-verified CLEAR at build (only the scan's own lander-note row). NO pitch row yet (HOLD).
- Owner emails: kristin@birdhouseinteriordesign.com (TDB article contact block, printed) + birdhouseid@gmail.com (FB page intro via SERP citation). Phone (864) 906-5399 (article + FB).

## Ops notes
- server.js: canonical OPEN/CLICK/CONTACT lines, 1×1 GIF, Brevo v3 relay (htmlContent/textContent, subject `[Trouvé Collective site] {purpose} from {name}`, replyTo sender, LANEBOX jarvis+websites@onsmalltalk.com), 303 → /thanks, 502 fallback carries no lane tokens
- PITCH_BODY.md staged (v7 `Website demo for Trouvé Collective`, 108 core words, 2 links: wildcard demo + founder bundle plink_1Ub6jJLvO6Vx44saHD4Vb037)
- If service is ever recreated under the same name it gets a NEW id — re-point the deploys row (UUID-join discipline, funnel_aggregate)
- Teardown = map-drop + router redeploy + serviceDelete (bare-id GraphQL shape) + gh delete + sites_agency_state delete + export/verify
