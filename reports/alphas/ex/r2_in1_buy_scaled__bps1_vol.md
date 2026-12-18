# r2_in1_buy_scaled__bps1_vol

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap; size LB, decayed over 40 sessions, sized by inverse volatility.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1000% / 31% / 141% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0069 / 2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.20 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.19 |
| residual Sharpe after momentum and reversal | 0.35 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.18 |
| rank IC x 100 | 0.81 | 0.20 |
| IC t-stat | 3.83 | 1.64 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.55 |
| Sharpe, gross, best-net half-life | 0.23 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.35** | -0.15 | 0.02 | 0.10 |
| unsmoothed (h0) | 0.24 | 0.35 | -0.15 | 0.02 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.21 | -0.08 | -0.14 | 0.11 | -0.00 | -0.42 | -0.04 | -0.25 | -0.09 | 0.27 | 0.28 | 0.16 | 0.29 | -0.17 | 0.30 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.24 | -0.90% | 1.17% | 9.3% |
| 2 | -0.42 | 0.09 | -0.91% | 0.85% | 6.8% |
| 5 | -0.42 | 0.02 | -0.90% | 0.70% | 5.6% |
| 10 | -0.37 | 0.04 | -0.77% | 0.60% | 4.7% |
| 20 | -0.28 | 0.11 | -0.55% | 0.51% | 4.0% |
| 40 | -0.18 | 0.19 | -0.33% | 0.43% | 3.4% |
| 60 | -0.15 | 0.23 | -0.25% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.81 | 0.79 | 0.81 | 0.80 | 0.79 | 0.80 | 0.77 | 0.79 | 0.74 | 0.78 | 0.82 | 0.87 | 0.83 | 0.84 | 0.83 | 0.82 | 0.79 | 0.81 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | -0.69 | -1.39 | -0.69 | -1.39 | 0.19 | -0.27 |
| 2013 | 0.86 | 0.45 | -0.26 | 0.45 | -0.26 | 0.47 | 0.03 |
| 2014 | 1.57 | -0.02 | -0.80 | -0.02 | -0.80 | -0.56 | -1.02 |
| 2015 | 0.55 | -0.13 | -0.74 | -0.13 | -0.74 | 0.04 | -0.30 |
| 2016 | -0.15 | 1.13 | 0.49 | 1.13 | 0.49 | 1.78 | 1.39 |
| 2017 | 1.12 | 0.43 | -0.26 | 0.43 | -0.26 | -0.53 | -0.98 |
| 2018 | 0.44 | 0.62 | -0.09 | 0.62 | -0.09 | -0.39 | -0.79 |
| 2019 | 0.99 | 1.20 | 0.58 | 1.20 | 0.58 | 1.95 | 1.61 |
| 2020 | 0.72 | -0.30 | -0.85 | -0.30 | -0.85 | -0.34 | -0.62 |
| 2021 | 1.58 | -0.17 | -0.85 | -0.17 | -0.85 | -0.35 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: 1000% of the gross P&L (31% of the absolute contributions); top 10 names: 141%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.72% against 0.51%).
- Against the market: long side 0.23% a year (Sharpe 0.09), short side 0.28% (Sharpe 0.23; positive = its names lagged the market); long share 45%. Raw: long 8.08%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | 0.95% | 0.54 | 0.44 |
| mid | -61% | -0.31% | -0.22 | 0.32 |
| high | -23% | -0.12% | -0.14 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.125% | 24.3% | 513 |
| AXK@2004-01-02 | AXDX | 0.122% | 23.8% | 1292 |
| IBTX@2013-04-03 | IBTX | -0.089% | -17.3% | 870 |
| MDCO@2004-01-02 |  | 0.089% | 17.3% | 2034 |
| WSBC@2004-01-02 | WSBC | 0.084% | 16.4% | 2505 |
| POL@2004-01-02 | AVNT | 0.083% | 16.1% | 2505 |
| KOD@2018-10-04 | KOD | 0.082% | 16.0% | 492 |
| SGEN@2004-01-02 | SGEN | 0.077% | 14.9% | 2505 |
| VIVO@2004-01-02 | VIVO | 0.076% | 14.9% | 2505 |
| NCMI@2007-02-08 | NCMI | 0.076% | 14.7% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00789 | 95.1% | 0.7504% | 14.6% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00864 | -62.3% | -0.5381% | -10.5% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01233 | -37.9% | -0.4675% | -9.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00650 | 62.1% | 0.4037% | 7.9% |  |
| 2018-07-25 | USNA@2004-01-02 | USNA | 0.01594 | 24.8% | 0.3959% | 7.7% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00609 | -64.0% | -0.3897% | -7.6% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01069 | -36.0% | -0.3849% | -7.5% |  |
| 2014-02-06 | AKAM@2004-01-02 | AKAM | 0.01851 | 20.6% | 0.3810% | 7.4% |  |
| 2012-10-26 | RGS@2004-01-02 | RGS | 0.02337 | -16.3% | -0.3802% | -7.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00411 | -81.2% | -0.3332% | -6.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.70 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **14,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
