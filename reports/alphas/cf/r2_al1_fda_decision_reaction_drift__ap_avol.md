# r2_al1_fda_decision_reaction_drift__ap_avol

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) for reactions with at least double the 63-session mean dollar volume on k-1 or k (the market noticed), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.06 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.19 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 38% / 112% |
| rank IC (1 session ahead), mean | 0.0188 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.96 |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 4.98% |
| daily turnover | 3.5% |
| cost-model cost a year | 3.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.55% / 2.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 1% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 1.01 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.85 | 0.64 |
| residual Sharpe after momentum and reversal | 1.06 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.08 |
| rank IC x 100 | 1.88 | 3.31 |
| IC t-stat | 1.40 | 1.42 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.17 |
| Sharpe, gross, best-net half-life | 1.06 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.96 | 0.94 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.06 | **1.06** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.85 | 0.85 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.05 | 0.02 | -0.08 | -0.04 | 0.03 | -0.01 | 0.03 | 0.02 | -0.05 | 0.03 | 0.00 | 0.01 | -0.03 | 0.02 | 1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.68 | 0.85 | 2.21% | 0.52% | 4.1% |
| 2 | 0.36 | 0.48 | 1.36% | 0.42% | 3.3% |
| 5 | 0.64 | 0.75 | 2.95% | 0.43% | 3.4% |
| 10 | 0.96 | 1.06 | 4.98% | 0.44% | 3.5% |
| 20 | -0.07 | 0.04 | -0.38% | 0.45% | 3.6% |
| 40 | -0.36 | -0.27 | -2.58% | 0.45% | 3.6% |
| 60 | -0.35 | -0.25 | -2.69% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.88 | 2.10 | 0.70 | -0.23 | -0.08 | 0.73 | 0.70 | 2.08 | 1.23 | 1.10 | 1.33 | 0.06 | 0.63 | 2.27 | 1.99 | 1.05 | 0.15 | -0.17 | 0.45 | 1.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.80 | 0.35 | 0.24 | 1.29 | 1.07 | 0.35 | 0.24 |
| 2023 | 3.03 | 1.55 | 1.45 | 0.59 | 0.45 | 1.55 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.06

- Top 1% of name-days: 105% of the gross P&L (38% of the absolute contributions); top 10 names: 112%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 6.18% against 5.51%).
- Against the market: long side 2.55% a year (Sharpe 0.42), short side 2.88% (Sharpe 0.61; positive = its names lagged the market); long share 47%. Raw: long 6.82%, short -1.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 2.44% | 0.81 | 0.07 |
| mid | 49% | 2.70% | 0.71 | 0.11 |
| high | 7% | 0.38% | 0.11 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWTX@2019-09-13 | SWTX | 2.922% | 53.0% | 21 |
| APLS@2017-11-09 | APLS | 2.036% | 36.9% | 182 |
| PFE@2004-01-02 | PFE | -1.978% | -35.9% | 182 |
| TGTX@2013-05-30 | TGTX | 1.857% | 33.7% | 168 |
| RVNC@2014-02-06 | RVNC | -1.560% | -28.3% | 182 |
| AXSM@2015-11-19 | AXSM | -1.513% | -27.4% | 182 |
| AMPH@2014-06-25 | AMPH | 1.403% | 25.5% | 149 |
| LLY@2004-01-02 | LLY | 1.152% | 20.9% | 182 |
| GBT@2015-08-12 |  | 1.032% | 18.7% | 68 |
| BAX@2004-01-02 | BAX | 0.835% | 15.2% | 182 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-30 | SWTX@2019-09-13 | SWTX | 0.19660 | 13.3% | 2.6087% | 23.8% |  |
| 2023-04-03 | APLS@2017-11-09 | APLS | 0.14566 | 16.3% | 2.3673% | 21.6% |  |
| 2023-12-05 | SWTX@2019-09-13 | SWTX | 0.18866 | -8.6% | -1.6209% | -14.8% |  |
| 2023-12-12 | SWTX@2019-09-13 | SWTX | 0.18740 | 7.3% | 1.3722% | 12.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00479 | 259.7% | -1.2431% | -11.3% |  |
| 2022-09-21 | AXSM@2015-11-19 | AXSM | 0.14103 | -7.9% | -1.1112% | -10.1% |  |
| 2022-09-26 | AXSM@2015-11-19 | AXSM | 0.11232 | -9.7% | -1.0951% | -10.0% |  |
| 2022-01-05 | HRTX@2014-01-23 | HRTX | 0.12555 | -8.7% | -1.0912% | -10.0% |  |
| 2022-01-03 | HRTX@2014-01-23 | HRTX | 0.12091 | 8.9% | 1.0727% | 9.8% |  |
| 2023-02-09 | BAX@2004-01-02 | BAX | -0.08699 | -12.1% | 1.0550% | 9.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 36% of the gross P&L (41% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.32% against 2.76%).
- Against the market: long side 0.33% a year (Sharpe 0.08), short side 2.45% (Sharpe 0.71; positive = its names lagged the market); long share 12%. Raw: long 0.40%, short 2.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.26% | 0.48 | 0.02 |
| mid | 63% | 1.74% | 0.66 | 0.04 |
| high | -9% | -0.24% | -0.14 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWTX@2019-09-13 | SWTX | 2.074% | 75.1% | 9 |
| LLY@2004-01-02 | LLY | 1.530% | 55.4% | 65 |
| PFE@2004-01-02 | PFE | -1.270% | -46.0% | 65 |
| RVNC@2014-02-06 | RVNC | 0.848% | 30.7% | 65 |
| ACAD@2004-05-27 | ACAD | 0.649% | 23.5% | 65 |
| PRVB@2018-07-24 | PRVB | -0.601% | -21.8% | 21 |
| BAX@2004-01-02 | BAX | 0.564% | 20.4% | 65 |
| RTRX@2014-01-10 | TVTX | -0.503% | -18.2% | 65 |
| BPMC@2015-04-30 | BPMC | -0.469% | -17.0% | 65 |
| GBT@2015-08-12 |  | -0.458% | -16.6% | 26 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-30 | SWTX@2019-09-13 | SWTX | 0.19660 | 13.3% | 2.6087% | 47.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00482 | 259.7% | -1.2507% | -22.8% |  |
| 2022-01-03 | HRTX@2014-01-23 | HRTX | 0.14030 | 8.9% | 1.2448% | 22.7% |  |
| 2022-01-05 | HRTX@2014-01-23 | HRTX | 0.13710 | -8.7% | -1.1916% | -21.7% |  |
| 2022-01-13 | GBT@2015-08-12 | GBT | 0.20950 | -4.9% | -1.0274% | -18.7% |  |
| 2022-01-14 | GBT@2015-08-12 | GBT | 0.21110 | 4.5% | 0.9592% | 17.5% |  |
| 2022-09-28 | LLY@2004-01-02 | LLY | 0.12646 | 7.5% | 0.9463% | 17.2% |  |
| 2023-05-25 | BPMC@2015-04-30 | BPMC | 0.14439 | -6.4% | -0.9261% | -16.9% |  |
| 2022-01-20 | GBT@2015-08-12 | GBT | 0.23165 | -3.8% | -0.8737% | -15.9% |  |
| 2023-12-21 | GKOS@2015-06-25 | GKOS | 0.11649 | 6.9% | 0.8064% | 14.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.56 | 1.24 | 1.46 |

## Trials

Trials in this window, every evaluation counted: **1,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
