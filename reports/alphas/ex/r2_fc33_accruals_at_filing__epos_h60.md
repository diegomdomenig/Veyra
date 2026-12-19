# r2_fc33_accruals_at_filing__epos_h60

Doubt test: __epos (eps_sue >= 0) held 60 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 13% / -15% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 5.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 5.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.75 |
| residual Sharpe after momentum and reversal | 0.69 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.98 |
| rank IC x 100 | 0.25 | 0.29 |
| IC t-stat | 5.17 | 5.67 |
| P&L t-stat, gross, unsmoothed | 2.23 | 2.40 |
| Sharpe, gross, best-net half-life | 0.45 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.69** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.69 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | -0.13 | 0.01 | -0.01 | -0.15 | 0.11 | 0.01 | -0.03 | 0.08 | -0.01 | -0.05 | 0.06 | 0.02 | 0.00 | 0.07 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.70 | -0.25% | 1.11% | 8.8% |
| 2 | -0.26 | 0.40 | -0.40% | 0.77% | 6.1% |
| 5 | -0.26 | 0.31 | -0.39% | 0.62% | 4.9% |
| 10 | -0.25 | 0.28 | -0.36% | 0.52% | 4.2% |
| 20 | -0.18 | 0.31 | -0.26% | 0.45% | 3.6% |
| 40 | -0.05 | 0.40 | -0.07% | 0.39% | 3.1% |
| 60 | 0.02 | 0.45 | 0.03% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.21 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.20 | 0.19 | 0.19 | 0.20 | 0.19 | 0.20 | 0.20 | 0.19 | 0.20 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.49 | -0.27 | 0.49 | -0.27 | 0.98 | 0.59 |
| 2013 | -0.02 | 0.38 | -0.85 | 0.38 | -0.85 | -0.25 | -0.85 |
| 2014 | 0.43 | 2.34 | 1.33 | 2.34 | 1.33 | 0.08 | -0.37 |
| 2015 | 0.35 | 0.67 | -0.24 | 0.67 | -0.24 | 0.16 | -0.30 |
| 2016 | 0.50 | 3.46 | 2.60 | 3.46 | 2.60 | 1.37 | 0.87 |
| 2017 | 0.18 | 0.28 | -0.65 | 0.28 | -0.65 | 0.88 | 0.45 |
| 2018 | 0.41 | 2.22 | 1.31 | 2.22 | 1.31 | 1.64 | 1.22 |
| 2019 | 0.29 | -0.00 | -1.00 | -0.00 | -1.00 | 0.46 | 0.02 |
| 2020 | -0.15 | -2.23 | -2.88 | -2.23 | -2.88 | -2.06 | -2.42 |
| 2021 | 0.44 | 1.05 | 0.28 | 1.05 | 0.28 | 2.03 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -50% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.38% against 1.11%).
- Against the market: long side 1.31% a year (Sharpe 0.72), short side -0.21% (Sharpe -0.12; positive = its names lagged the market); long share 119%. Raw: long 9.18%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.63% | 0.66 | 0.29 |
| mid | 49% | 0.54% | 0.54 | 0.32 |
| high | -5% | -0.06% | -0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.113% | -10.2% | 903 |
| TEX@2004-01-02 | TEX | 0.083% | 7.5% | 1092 |
| OSTK@2004-01-02 | OSTK | -0.077% | -7.0% | 800 |
| CONN@2004-01-02 | CONN | 0.071% | 6.4% | 805 |
| MGNX@2013-10-10 | MGNX | -0.064% | -5.8% | 517 |
| EBAY@2004-01-02 | EBAY | -0.058% | -5.2% | 1421 |
| BWS@2004-01-02 | CAL | -0.058% | -5.2% | 1108 |
| ACXM@2004-01-02 | RAMP | -0.056% | -5.1% | 1204 |
| PBYI@2012-10-19 | PBYI | 0.055% | 5.0% | 647 |
| BKS@2004-01-02 | BKS | 0.055% | 4.9% | 905 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.01647 | 29.2% | 0.4810% | 4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00197 | 230.9% | -0.4555% | -4.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00429 | 103.9% | -0.4462% | -4.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00340 | 130.4% | -0.4435% | -4.0% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.04022 | 9.3% | 0.3731% | 3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00248 | 134.8% | -0.3339% | -3.0% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00757 | -42.8% | 0.3245% | 2.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00319 | 98.0% | -0.3125% | -2.8% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.01280 | 20.9% | 0.2681% | 2.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00258 | 99.8% | 0.2570% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.20 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **81,755**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
