# Build note — BTC Tomorrow call, 2026-12-09

## Entry text (289 chars / 289 bytes, gate is 1–400 chars)

> Tomorrow BTC gives back the relief bounce and falls to $44,000 as traders de-risk into the Fed's December 9 decision, where a quarter-point hike to 4.00-4.25% is priced at over 90% and a hawkish dot plot would punish risk. The call is dead if BTC trades above $48,272, the December 8 high.

## Market facts (verified 2026-12-08 ~08:08 Taipei / 00:08 UTC)

Daily closes are OKX BTC-USDT daily candles (UTC+8 days, confirmed candles only).
A live snapshot is NEVER a close — only the confirmed candles below count as closes.

| Date (UTC+8) | Open | High | Low | Close |
|---|---|---|---|---|
| 2026-12-01 | 58,899.8 | 61,500 | 57,873 | 61,030.4 |
| 2026-12-02 | 61,028.3 | 61,147.1 | 59,219 | 59,701.5 |
| 2026-12-03 | 59,701.6 | 60,203.1 | 50,847 | 54,679.5 |
| 2026-12-04 | 54,679.5 | 55,063.2 | 50,100 | 51,149.2 |
| 2026-12-05 | 51,147.2 | 51,459.4 | 40,787.1 | 42,268.3 |
| 2026-12-06 | 42,264.9 | 47,312.4 | 42,007.9 | 46,415.9 |
| 2026-12-07 | 46,415.9 | 48,764 | 45,538.5 | 47,616.3 |

Source: OKX `GET /api/v5/market/candles?instId=BTC-USDT&bar=1D`, fetched 2026-12-08 08:08 Taipei.

Live snapshot (NOT a close): CoinGecko BTC $47,467 at 2026-12-08 00:07:51 UTC
(`last_updated_at` 1796688446), +2.15% in 24h. OKX Dec 8 candle in progress at the
same time: open 47,615.9, high 48,272.1, low 47,161.5, last 47,464.5.

Context: BTC fell from ~$61,500 (Dec 1 high) to a $40,787 intraday low on Dec 5,
then bounced: Dec 6 close $46,415.9, Dec 7 close $47,616.3. The call is a
give-back of that relief bounce, not a fresh-crash prediction.

## Catalyst (verified by web search, 2026-12-08 08:08 Taipei)

- FOMC meets December 8–9, 2026; decision Wednesday Dec 9, 14:00 ET (19:00 UTC),
  press conference 14:30 ET, with a new Summary of Economic Projections (dot plot).
- Consensus is a quarter-point HIKE to 4.00–4.25% (current range 3.75–4.00%):
  Reuters poll of 101 economists unanimous for a hike; CME FedWatch 93–96% hike
  odds (as of Nov 20). Chair: Kevin Warsh.
- Mechanism: traders de-risk into the decision; a hawkish dot plot punishes risk
  assets, and BTC's relief bounce is the most exposed leg after a -33% drawdown.

## Invalidation

BTC trading above $48,272 — the December 8 intraday high on OKX at build time.
A break above it means the bounce is extending, not giving back.

## Rebuild / re-verification for the parent (before the T-40m submit, 2026-12-09 07:20 Taipei)

Re-fetch within 30 minutes of submit and rebuild only if a fact moved:
1. OKX daily candles (same endpoint) — Dec 8 close (UTC+8 day) once confirmed.
2. CoinGecko simple price for the live snapshot — label it live, never a close.
3. Fed decision timing/odds — decision is Dec 9 14:00 ET; if the hike consensus
   breaks (e.g. odds collapse below 50%), the catalyst thesis needs rework.
4. If the Dec 8 high is exceeded before submit, the $48,272 invalidation level
   is stale and must be reset to the new high.
