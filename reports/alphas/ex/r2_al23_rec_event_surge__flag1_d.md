# r2_al23_rec_event_surge__flag1_d

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 1, else 0; recomputed every session.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.96 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.97 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 21% / 40% |
| rank IC (1 session ahead), mean | 0.0110 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0110 / 4.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.83 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.63 |
| annual return, net of 5 bps | 3.07% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 2.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.89 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.95 | 0.84 |
| residual Sharpe after momentum and reversal | 0.96 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.77 |
| rank IC x 100 | 1.10 | 0.44 |
| IC t-stat | 4.64 | 2.84 |
| P&L t-stat, gross, unsmoothed | 3.11 | 2.78 |
| Sharpe, gross, best-net half-life | 1.00 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 0.76 |
| best-net half-life | 10 | 5 |
| style R² | 0.03 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.01 | **0.96** | 0.10 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.95 | 0.91 | 0.09 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.04 | 0.06 | 0.02 | -0.01 | -0.05 | 0.12 | -0.02 | 0.06 | -0.01 | -0.06 | -0.09 | -0.05 | -0.10 | 0.00 | 0.03 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.70 | 0.95 | 2.54% | 0.69% | 5.5% |
| 2 | 0.77 | 0.97 | 2.82% | 0.49% | 3.9% |
| 5 | 0.83 | 1.01 | 3.05% | 0.42% | 3.3% |
| 10 | 0.84 | 1.00 | 3.07% | 0.38% | 3.0% |
| 20 | 0.77 | 0.93 | 2.80% | 0.35% | 2.8% |
| 40 | 0.61 | 0.77 | 2.15% | 0.32% | 2.5% |
| 60 | 0.47 | 0.63 | 1.60% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.10 | 1.11 | 1.09 | 1.08 | 1.11 | 1.11 | 1.10 | 1.08 | 1.08 | 1.08 | 1.07 | 1.00 | 1.02 | 1.07 | 1.05 | 1.02 | 1.05 | 1.07 | 1.06 | 1.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.04 | 0.45 | 0.07 | 0.66 | 0.25 | 0.41 | 0.04 |
| 2013 | 1.13 | 1.27 | 1.02 | 1.45 | 1.09 | 1.09 | 0.86 |
| 2014 | 1.62 | 1.26 | 1.02 | 1.41 | 1.06 | 1.48 | 1.25 |
| 2015 | 1.00 | 1.56 | 1.37 | 1.37 | 1.09 | 1.59 | 1.42 |
| 2016 | 1.13 | 1.42 | 1.22 | 0.72 | 0.42 | 1.59 | 1.40 |
| 2017 | 0.08 | -1.71 | -1.90 | -1.91 | -2.17 | -1.78 | -1.96 |
| 2018 | 1.43 | 1.52 | 1.31 | 1.53 | 1.24 | 1.46 | 1.27 |
| 2019 | 0.48 | 1.32 | 1.18 | 1.12 | 0.92 | 1.40 | 1.27 |
| 2020 | 1.28 | 2.05 | 1.86 | 2.19 | 1.93 | 1.75 | 1.57 |
| 2021 | 1.80 | 0.98 | 0.82 | 1.31 | 1.08 | 0.92 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.01

- Top 1% of name-days: 17% of the gross P&L (21% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.42% against 3.69%).
- Against the market: long side 1.61% a year (Sharpe 0.37), short side 2.09% (Sharpe 0.39; positive = its names lagged the market); long share 44%. Raw: long 8.61%, short -4.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.48% | 0.72 | 0.18 |
| mid | 44% | 1.63% | 0.73 | 0.22 |
| high | 16% | 0.58% | 0.24 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.450% | 12.2% | 1616 |
| ENDP@2004-01-02 | ENDP | 0.262% | 7.1% | 1704 |
| MYL@2004-01-02 |  | 0.222% | 6.0% | 2000 |
| ABT@2004-01-02 | ABT | -0.203% | -5.5% | 2273 |
| AKN@2004-11-24 | AKRX | 0.191% | 5.2% | 1517 |
| LCI@2004-01-02 | LCI | 0.190% | 5.2% | 1639 |
| HAE@2004-01-02 | HAE | 0.182% | 4.9% | 2273 |
| SPPI@2004-01-02 | SPPI | 0.176% | 4.8% | 1348 |
| SPNC@2004-01-02 |  | -0.173% | -4.7% | 842 |
| VRAY@2016-03-31 | VRAY | 0.166% | 4.5% | 273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03228 | -60.0% | 1.9367% | 5.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03297 | -54.0% | 1.7806% | 4.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.03025 | 46.8% | -1.4155% | -3.8% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03164 | -33.3% | 1.0523% | 2.9% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.02780 | -35.2% | 0.9774% | 2.7% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.04026 | -23.8% | 0.9588% | 2.6% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02827 | 32.9% | -0.9289% | -2.5% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02302 | -36.7% | 0.8448% | 2.3% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.03525 | -22.9% | 0.8069% | 2.2% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.02256 | 35.3% | -0.7961% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 9% of the gross P&L (22% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.24% against 3.46%).
- Against the market: long side 1.63% a year (Sharpe 0.37), short side 1.84% (Sharpe 0.35; positive = its names lagged the market); long share 47%. Raw: long 8.63%, short -5.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.30% | 0.64 | 0.18 |
| mid | 43% | 1.50% | 0.67 | 0.22 |
| high | 19% | 0.65% | 0.27 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.418% | 12.1% | 1616 |
| AKN@2004-11-24 | AKRX | 0.241% | 7.0% | 1517 |
| ENDP@2004-01-02 | ENDP | 0.237% | 6.8% | 1704 |
| MYL@2004-01-02 |  | 0.216% | 6.3% | 2000 |
| HAE@2004-01-02 | HAE | 0.196% | 5.7% | 2273 |
| ABT@2004-01-02 | ABT | -0.189% | -5.5% | 2273 |
| SPNC@2004-01-02 |  | -0.185% | -5.4% | 842 |
| ABMD@2004-01-02 | ABMD | 0.183% | 5.3% | 2273 |
| IART@2004-01-02 | IART | -0.172% | -5.0% | 2273 |
| BSX@2004-01-02 | BSX | -0.153% | -4.4% | 2273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03052 | -60.0% | 1.8311% | 5.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02956 | -54.0% | 1.5965% | 4.6% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02887 | 46.8% | -1.3511% | -3.9% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.02872 | -35.2% | 1.0095% | 2.9% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02901 | -33.3% | 0.9650% | 2.8% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02803 | 32.9% | -0.9208% | -2.7% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.03745 | -23.8% | 0.8917% | 2.6% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.03033 | -28.1% | 0.8537% | 2.5% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02224 | -36.7% | 0.8161% | 2.4% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.02076 | 35.3% | -0.7326% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.05 | 1.15 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **76,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
