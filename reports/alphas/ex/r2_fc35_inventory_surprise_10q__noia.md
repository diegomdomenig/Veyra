# r2_fc35_inventory_surprise_10q__noia

The main in SIC 20-39 or 50-59 without the inventory / assets floor (every name with the ratio); DECAY 40; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 14% / -46% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.42 |
| residual Sharpe after momentum and reversal | 0.26 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.44 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.58 | 1.33 |
| P&L t-stat, gross, unsmoothed | 1.03 | 1.46 |
| Sharpe, gross, best-net half-life | -0.16 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.36 |
| best-net half-life | 60 | 40 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.26** | 0.08 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.30 | 0.26 | 0.08 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.02 | -0.01 | 0.02 | 0.01 | 0.18 | -0.02 | -0.01 | 0.10 | -0.09 | -0.09 | -0.06 | -0.03 | 0.16 | 0.07 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.30 | -1.44% | 1.79% | 14.2% |
| 2 | -0.70 | 0.06 | -1.32% | 1.19% | 9.5% |
| 5 | -0.64 | -0.00 | -1.12% | 0.87% | 6.9% |
| 10 | -0.57 | -0.05 | -0.92% | 0.59% | 4.7% |
| 20 | -0.54 | -0.12 | -0.86% | 0.43% | 3.4% |
| 40 | -0.51 | -0.14 | -0.83% | 0.35% | 2.8% |
| 60 | -0.51 | -0.16 | -0.83% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.04 | 0.01 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.02 | -0.00 | -0.01 | 0.01 | 0.01 | -0.00 | 0.02 | -0.02 | 0.00 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.83 | 0.08 | 0.83 | 0.08 | -0.49 | -0.80 |
| 2013 | -0.02 | -0.69 | -1.93 | -0.69 | -1.93 | -0.42 | -0.81 |
| 2014 | 0.37 | 1.51 | 0.38 | 1.51 | 0.38 | -0.35 | -0.76 |
| 2015 | 0.19 | 1.83 | 0.63 | 1.83 | 0.63 | 0.44 | 0.04 |
| 2016 | 0.16 | 0.85 | -0.38 | 0.85 | -0.38 | 0.49 | 0.09 |
| 2017 | 0.01 | -0.67 | -2.06 | -0.67 | -2.06 | -0.56 | -1.01 |
| 2018 | 0.09 | 0.64 | -0.51 | 0.64 | -0.51 | 1.04 | 0.69 |
| 2019 | -0.22 | -1.15 | -2.17 | -1.15 | -2.17 | -0.51 | -0.81 |
| 2020 | -0.19 | -0.66 | -1.50 | -0.66 | -1.50 | -0.82 | -1.12 |
| 2021 | 0.28 | 0.88 | -0.14 | 0.88 | -0.14 | 0.04 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 7% of the gross P&L (14% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.68% against 0.60%).
- Against the market: long side 0.24% a year (Sharpe 0.11), short side 0.35% (Sharpe 0.16; positive = its names lagged the market); long share 41%. Raw: long 7.68%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 150% | 0.90% | 0.76 | 0.28 |
| mid | -19% | -0.11% | -0.09 | 0.28 |
| high | -31% | -0.18% | -0.14 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KSS@2004-01-02 | KSS | -0.214% | -35.8% | 1188 |
| FSLR@2006-11-17 | FSLR | 0.119% | 19.8% | 1597 |
| CMVT@2004-01-02 | CMVT | -0.116% | -19.3% | 26 |
| CONN@2004-01-02 | CONN | 0.115% | 19.2% | 960 |
| A@2004-01-02 | A | -0.100% | -16.7% | 1556 |
| MRVL@2004-01-02 | MRVL | 0.088% | 14.8% | 1342 |
| JOYG@2004-01-02 |  | 0.087% | 14.6% | 827 |
| ANF@2004-01-02 | ANF | -0.085% | -14.3% | 1417 |
| GME@2004-01-02 | GME | -0.083% | -14.0% | 1411 |
| LTD@2004-01-02 | LB | -0.083% | -13.8% | 1501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.02938 | -48.4% | -1.4234% | -23.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00664 | 134.8% | -0.8957% | -15.0% |  |
| 2012-10-19 | MRVL@2004-01-02 | MRVL | -0.04459 | -14.3% | 0.6381% | 10.7% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01111 | 52.1% | 0.5794% | 9.7% |  |
| 2012-07-05 | KSS@2004-01-02 | KSS | -0.08298 | 6.3% | -0.5194% | -8.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00495 | 92.7% | -0.4585% | -7.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00421 | -92.8% | 0.3905% | 6.5% | yes |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00904 | 42.6% | 0.3853% | 6.5% |  |
| 2012-10-11 | JCP@2004-01-02 | JCP | 0.04508 | 8.4% | 0.3789% | 6.3% |  |
| 2013-01-24 | KSS@2004-01-02 | KSS | -0.10620 | 3.3% | -0.3544% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.05 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **86,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
