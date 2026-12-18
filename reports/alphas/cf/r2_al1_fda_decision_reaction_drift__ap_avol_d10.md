# r2_al1_fda_decision_reaction_drift__ap_avol_d10

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 10.

Family AL, catalogue idea AL1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.60** |
| Sharpe, gross, unsmoothed | -1.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.60 / -1.05 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.54 / -1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 36% / 28% |
| rank IC (1 session ahead), mean | 0.0085 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.45 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 1.1% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.75% / 3.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.44 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | -1.03 | -0.69 |
| residual Sharpe after momentum and reversal | 0.60 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.46 |
| rank IC x 100 | 0.85 | 1.57 |
| IC t-stat | 0.55 | 0.79 |
| P&L t-stat, gross, unsmoothed | -1.45 | -0.96 |
| Sharpe, gross, best-net half-life | 0.60 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.38 |
| best-net half-life | 10 | 40 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.60 | **0.60** | -0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | -1.03 | -1.05 | 0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.04 | 0.05 | -0.04 | -0.02 | -0.02 | -0.01 | -0.10 | 0.02 | 0.05 | -0.02 | 0.02 | -0.04 | 0.09 | 0.04 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -1.03 | -1.38% | 0.13% | 1.1% |
| 2 | 0.11 | 0.20 | 0.18% | 0.13% | 1.0% |
| 5 | 0.45 | 0.52 | 0.87% | 0.13% | 1.0% |
| 10 | 0.52 | 0.60 | 1.09% | 0.14% | 1.1% |
| 20 | -0.25 | -0.18 | -0.80% | 0.17% | 1.4% |
| 40 | 0.14 | 0.23 | 0.48% | 0.22% | 1.8% |
| 60 | -0.63 | -0.52 | -2.50% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.85 | 0.91 | 2.13 | 5.05 | 4.89 | 6.86 | 4.74 | 7.05 | 6.95 | 5.92 | 6.14 | 5.83 | 1.27 | 0.84 | -0.75 | -1.65 | -1.36 | 2.01 | 6.09 | 4.94 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.24 | 1.38 | 1.29 | 0.11 | -0.22 | 1.38 | 1.29 |
| 2023 | -0.26 | -0.10 | -0.17 | -1.51 | -1.59 | -0.10 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.60

- Top 1% of name-days: -26% of the gross P&L (36% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.15% against 1.26%).
- Against the market: long side -1.75% a year (Sharpe -0.62), short side 3.03% (Sharpe 1.13; positive = its names lagged the market); long share -137%. Raw: long 0.38%, short 0.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.20% | 0.17 | 0.02 |
| mid | 153% | 1.93% | 1.01 | 0.03 |
| high | -69% | -0.87% | -0.47 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PFE@2004-01-02 | PFE | -1.757% | -138.9% | 58 |
| LLY@2004-01-02 | LLY | 1.120% | 88.6% | 58 |
| TGTX@2013-05-30 | TGTX | 0.966% | 76.4% | 58 |
| MRK@2004-01-02 | MRK | -0.506% | -40.0% | 58 |
| ABBVw@2012-12-10 | ABBV | -0.438% | -34.6% | 58 |
| MRNA@2018-12-07 | MRNA | 0.299% | 23.6% | 58 |
| BAX@2004-01-02 | BAX | 0.265% | 21.0% | 58 |
| NVAX@2004-01-02 | NVAX | 0.134% | 10.6% | 58 |
| AVIR@2020-10-30 | AVIR | 0.133% | 10.5% | 20 |
| INGN@2014-02-14 | INGN | 0.132% | 10.4% | 30 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-01-28 | GBT@2015-08-12 | GBT | 0.18144 | 6.8% | 1.2294% | 48.9% |  |
| 2022-01-05 | GBT@2015-08-12 | GBT | 0.18025 | -5.7% | -1.0202% | -40.6% |  |
| 2022-01-18 | GBT@2015-08-12 | GBT | 0.18175 | -5.4% | -0.9781% | -38.9% |  |
| 2022-01-31 | GBT@2015-08-12 | GBT | 0.18272 | 5.2% | 0.9529% | 37.9% |  |
| 2023-12-21 | GKOS@2015-06-25 | GKOS | 0.13544 | 6.9% | 0.9375% | 37.3% |  |
| 2022-01-13 | GBT@2015-08-12 | GBT | 0.18039 | -4.9% | -0.8846% | -35.2% |  |
| 2022-01-14 | GBT@2015-08-12 | GBT | 0.18108 | 4.5% | 0.8228% | 32.7% |  |
| 2023-01-06 | BAX@2004-01-02 | BAX | -0.09752 | -7.8% | 0.7643% | 30.4% |  |
| 2022-01-24 | GBT@2015-08-12 | GBT | 0.17982 | 4.2% | 0.7589% | 30.2% |  |
| 2023-01-09 | BAX@2004-01-02 | BAX | -0.09752 | -7.7% | 0.7548% | 30.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.03

- Top 1% of name-days: 89% of the gross P&L (29% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe -1.08 (return a year -1.30% against -1.24%).
- Against the market: long side -0.35% a year (Sharpe -0.27), short side -0.87% (Sharpe -0.86; positive = its names lagged the market); long share 29%. Raw: long 0.51%, short -1.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | -0.47% | -0.50 | 0.01 |
| mid | 38% | -0.47% | -0.37 | 0.01 |
| high | 24% | -0.30% | -0.49 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | -0.792% | 64.0% | 18 |
| PFE@2004-01-02 | PFE | -0.401% | 32.4% | 18 |
| BAX@2004-01-02 | BAX | -0.256% | 20.7% | 18 |
| MRNA@2018-12-07 | MRNA | 0.133% | -10.7% | 18 |
| SILK@2019-04-04 | SILK | -0.129% | 10.4% | 18 |
| CYTK@2004-04-29 | CYTK | 0.124% | -10.0% | 18 |
| NVCR@2015-10-02 | NVCR | -0.112% | 9.0% | 18 |
| TMCI@2021-04-23 | TMCI | -0.108% | 8.7% | 8 |
| KRTX@2019-06-28 | KRTX | 0.101% | -8.2% | 18 |
| ABBVw@2012-12-10 | ABBV | 0.094% | -7.6% | 18 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-21 | GKOS@2015-06-25 | GKOS | 0.13550 | 6.9% | 0.9380% | -38.1% |  |
| 2023-01-04 | TGTX@2013-05-30 | TGTX | 0.10571 | -7.3% | -0.7766% | 31.6% |  |
| 2023-01-05 | TGTX@2013-05-30 | TGTX | 0.12530 | -4.6% | -0.5727% | 23.3% |  |
| 2023-12-19 | PFE@2004-01-02 | PFE | -0.12935 | 4.1% | -0.5258% | 21.4% |  |
| 2023-12-22 | GKOS@2015-06-25 | GKOS | 0.13561 | -3.3% | -0.4414% | 17.9% |  |
| 2023-12-26 | GKOS@2015-06-25 | GKOS | 0.13567 | -3.1% | -0.4202% | 17.1% |  |
| 2023-12-19 | GKOS@2015-06-25 | GKOS | 0.13570 | 2.8% | 0.3759% | -15.3% |  |
| 2023-12-21 | PFE@2004-01-02 | PFE | -0.12889 | 2.5% | -0.3172% | 12.9% |  |
| 2023-12-20 | GKOS@2015-06-25 | GKOS | 0.13563 | -2.0% | -0.2738% | 11.1% |  |
| 2023-01-04 | BAX@2004-01-02 | BAX | -0.10779 | 2.5% | -0.2724% | 11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -2.31 | 4.33 | 2.11 |

## Trials

Trials in this window, every evaluation counted: **3,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
