# r2_ma15_overnight_macro_gap__rel_f1530

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__f1530`` (factor moves to 15:30 where available, orthogonal to the move to 15:30) only on 08:30 headline release sessions; flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.90** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.87 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.82 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 1% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.65 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.88 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.42 | -0.17 |
| residual Sharpe after momentum and reversal | 0.87 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.80 |
| rank IC x 100 | -0.06 | -0.05 |
| IC t-stat | -0.16 | -0.10 |
| P&L t-stat, gross, unsmoothed | -0.65 | -0.23 |
| Sharpe, gross, best-net half-life | 0.85 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.47 |
| best-net half-life | 40 | 40 |
| style R² | 0.48 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.90 | **0.87** | 0.13 | 0.03 | 0.07 |
| unsmoothed (h0) | -0.42 | -0.40 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | -0.02 | -0.17 | -0.11 | -0.10 | 0.31 | -0.07 | -0.12 | 0.16 | 0.39 | 0.56 | 0.31 | 0.42 | -0.07 | 0.48 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.39 | -0.42 | -6.06% | 5.57% | 44.2% |
| 2 | -1.43 | 0.57 | -3.00% | 3.98% | 31.6% |
| 5 | -0.36 | 0.61 | -0.85% | 2.02% | 16.0% |
| 10 | 0.04 | 0.80 | 0.11% | 1.53% | 12.1% |
| 20 | 0.37 | 0.90 | 0.95% | 1.10% | 8.7% |
| 40 | 0.44 | 0.85 | 1.18% | 0.85% | 6.7% |
| 60 | 0.35 | 0.74 | 0.92% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.65 | 0.11 | 0.13 | 0.00 | -0.64 | 1.40 | -0.25 | 0.71 | -0.34 | 0.61 | 0.23 | -0.73 | 0.15 | -0.43 | 0.21 | -0.56 | 0.08 | -0.21 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.31 | 0.81 | 0.34 | 0.16 | -4.29 | 0.80 | 0.41 |
| 2023 | -0.46 | 1.11 | 0.45 | -1.52 | -7.43 | 0.96 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.90

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.05% against 2.29%).
- Against the market: long side 2.06% a year (Sharpe 0.91), short side 0.20% (Sharpe 0.13; positive = its names lagged the market); long share 91%. Raw: long 2.99%, short -0.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.64% | 0.54 | 0.31 |
| mid | 56% | 1.28% | 1.25 | 0.32 |
| high | 16% | 0.37% | 0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | -0.142% | -6.2% | 372 |
| WTI@2005-01-28 | WTI | 0.136% | 6.0% | 183 |
| SIGA@2004-01-02 | SIGA | 0.134% | 5.8% | 270 |
| SWN@2004-01-02 | SWN | -0.122% | -5.3% | 417 |
| RES@2004-01-02 | RES | -0.095% | -4.2% | 414 |
| TEN@2004-01-02 |  | 0.094% | 4.1% | 231 |
| HMST@2012-02-10 | HMST | 0.084% | 3.7% | 461 |
| MPET@2004-01-02 | TELL | 0.083% | 3.6% | 20 |
| CTL@2004-01-02 | LUMN | -0.080% | -3.5% | 291 |
| VRX@2004-01-02 | BHC | -0.080% | -3.5% | 478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00215 | 93.9% | 0.2018% | 4.4% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | 0.00519 | -35.0% | -0.1817% | -4.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00121 | 124.8% | 0.1513% | 3.3% |  |
| 2022-05-09 | RES@2004-01-02 | RES | 0.00939 | -14.0% | -0.1319% | -2.9% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00201 | 63.4% | 0.1276% | 2.8% |  |
| 2022-04-08 | SWN@2004-01-02 | SWN | -0.02833 | 4.3% | -0.1219% | -2.7% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | -0.00404 | -27.9% | 0.1126% | 2.5% |  |
| 2022-04-12 | LBRT@2018-01-12 | LBRT | 0.02319 | 4.7% | 0.1098% | 2.4% |  |
| 2023-02-10 | LGF@2004-01-02 | LGF.A | -0.00430 | 25.3% | -0.1089% | -2.4% |  |
| 2023-06-30 | CBAY@2014-06-20 | CBAY | -0.00264 | 39.7% | -0.1049% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: 106% of the gross P&L (9% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.27% against -0.43%).
- Against the market: long side 0.21% a year (Sharpe 0.21), short side -0.64% (Sharpe -0.69; positive = its names lagged the market); long share -48%. Raw: long -5.10%, short 4.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | 0.07% | 0.13 | 0.07 |
| mid | 63% | -0.27% | -0.55 | 0.08 |
| high | 52% | -0.23% | -0.38 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | -0.095% | 21.9% | 18 |
| MAXR@2017-10-10 | MAXR | -0.068% | 15.7% | 83 |
| EBIX@2004-01-02 | EBIX | 0.051% | -11.7% | 117 |
| KAR@2009-12-11 | KAR | -0.050% | 11.5% | 122 |
| SAGE@2014-07-18 | SAGE | -0.042% | 9.7% | 122 |
| BBBY@2004-01-02 | BBBY | -0.039% | 9.0% | 49 |
| EWBC@2004-01-02 | EWBC | 0.036% | -8.2% | 122 |
| AVLR@2018-06-15 | AVLR | 0.035% | -8.0% | 53 |
| NOW@2012-06-29 | NOW | 0.034% | -7.8% | 122 |
| LPI@2011-12-15 | VTLE | -0.032% | 7.4% | 122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00074 | 259.7% | -0.1917% | 22.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00098 | 124.8% | -0.1222% | 14.2% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00058 | 82.8% | -0.0477% | 5.5% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | 0.00108 | 40.7% | 0.0440% | -5.1% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00074 | 57.7% | 0.0425% | -4.9% |  |
| 2022-02-25 | KAR@2009-12-11 | KAR | -0.00109 | 38.3% | -0.0417% | 4.8% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | 0.00075 | 54.3% | 0.0406% | -4.7% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00060 | 66.3% | 0.0396% | -4.6% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00057 | 67.7% | -0.0385% | 4.5% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | 0.00071 | -53.6% | -0.0381% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.15 | -0.87 |

## Trials

Trials in this window, every evaluation counted: **1,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
