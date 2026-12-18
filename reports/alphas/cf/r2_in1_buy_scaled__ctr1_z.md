# r2_in1_buy_scaled__ctr1_z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / 2), decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 157% / 31% / -110% |
| rank IC (1 session ahead), mean | 0.0085 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0110 / -1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 10.2% |
| cost-model cost a year | 4.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.06 |
| residual Sharpe after momentum and reversal | 0.31 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.08 |
| rank IC x 100 | 0.85 | 0.05 |
| IC t-stat | 1.82 | 0.16 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.08 |
| Sharpe, gross, best-net half-life | 0.28 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.33 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.31** | -0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.28 | 0.31 | -0.05 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.16 | 0.21 | 0.06 | 0.03 | 0.15 | -0.11 | 0.03 | 0.07 | -0.15 | -0.05 | -0.16 | -0.30 | -0.16 | 0.06 | 0.13 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.28 | -0.84% | 1.28% | 10.2% |
| 2 | -0.36 | 0.14 | -0.86% | 0.95% | 7.5% |
| 5 | -0.45 | -0.01 | -1.06% | 0.78% | 6.2% |
| 10 | -0.68 | -0.28 | -1.53% | 0.65% | 5.1% |
| 20 | -1.04 | -0.67 | -2.19% | 0.52% | 4.1% |
| 40 | -1.33 | -0.99 | -2.65% | 0.43% | 3.4% |
| 60 | -1.35 | -1.02 | -2.63% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.85 | 0.90 | 0.91 | 0.87 | 0.82 | 0.80 | 0.82 | 0.70 | 0.69 | 0.69 | 0.66 | 0.68 | 0.70 | 0.63 | 0.67 | 0.66 | 0.61 | 0.62 | 0.67 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.08 | -0.68 | -1.26 | -0.68 | -1.26 | -0.68 | -1.26 |
| 2023 | 0.61 | 1.49 | 0.78 | 1.49 | 0.78 | 1.49 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 157% of the gross P&L (31% of the absolute contributions); top 10 names: -110%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.84% against 0.69%).
- Against the market: long side 0.85% a year (Sharpe 0.31), short side -0.16% (Sharpe -0.07; positive = its names lagged the market); long share 124%. Raw: long 1.77%, short -1.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -77% | -0.53% | -0.30 | 0.34 |
| mid | 271% | 1.86% | 1.07 | 0.29 |
| high | -94% | -0.65% | -0.46 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOD@2018-10-04 | KOD | -0.438% | -63.8% | 40 |
| GPAC@2015-10-29 | PRPL | -0.373% | -54.4% | 83 |
| KRTX@2019-06-28 | KRTX | 0.357% | 52.0% | 480 |
| BBBY@2004-01-02 | BBBY | 0.330% | 48.0% | 190 |
| RCII@2004-01-02 | UPBD | -0.309% | -45.0% | 501 |
| TPIC@2016-07-22 | TPIC | -0.307% | -44.7% | 439 |
| CUTR@2004-03-31 | CUTR | -0.262% | -38.1% | 461 |
| FARO@2004-01-02 | FARO | 0.247% | 36.0% | 501 |
| CERE@2020-10-28 | CERE | 0.237% | 34.5% | 312 |
| UPLD@2014-11-06 | UPLD | -0.234% | -34.1% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00872 | -80.4% | -0.7015% | -51.4% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00753 | 71.8% | 0.5413% | 39.7% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00601 | 53.7% | -0.3232% | -23.7% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00752 | -42.9% | -0.3229% | -23.7% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | 0.00752 | 40.1% | 0.3014% | 22.1% |  |
| 2022-09-22 | PTIE@2004-01-02 | SAVA | 0.00816 | 35.7% | 0.2909% | 21.3% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.00862 | 31.6% | 0.2727% | 20.0% |  |
| 2023-01-09 | NSTG@2013-06-26 | NSTG | 0.00987 | 25.9% | 0.2561% | 18.8% |  |
| 2022-08-03 | TUP@2004-01-02 | TUP | 0.00759 | 32.4% | 0.2456% | 18.0% |  |
| 2022-08-08 | BBBY@2004-01-02 | BBBY | 0.00602 | 39.8% | 0.2399% | 17.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.88 | 0.55 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
