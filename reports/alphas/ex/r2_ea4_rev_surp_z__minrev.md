# r2_ea4_rev_surp_z__minrev

EA4 main score on releases with a revenue consensus of at least $50M for the quarter (drops pre-revenue firms, where revenue is lumpy or ill-defined).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0045 / 3.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.49 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.15 |
| residual Sharpe after momentum and reversal | 0.40 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.54 |
| rank IC x 100 | 0.32 | 0.34 |
| IC t-stat | 4.00 | 3.98 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.46 |
| Sharpe, gross, best-net half-life | 0.55 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.40** | 0.36 | 0.00 | 0.56 |
| unsmoothed (h0) | 0.19 | -0.01 | 0.25 | -0.02 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.21 | 0.03 | -0.07 | 0.08 | 0.69 | -0.01 | 0.43 | 0.10 | -0.39 | -0.36 | -0.29 | -0.29 | 0.39 | 0.61 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.19 | -1.68% | 1.80% | 14.3% |
| 2 | -0.60 | 0.18 | -1.10% | 1.19% | 9.4% |
| 5 | -0.27 | 0.33 | -0.48% | 0.82% | 6.5% |
| 10 | -0.04 | 0.41 | -0.08% | 0.59% | 4.7% |
| 20 | 0.10 | 0.45 | 0.19% | 0.45% | 3.6% |
| 40 | 0.22 | 0.52 | 0.47% | 0.37% | 2.9% |
| 60 | 0.28 | 0.55 | 0.62% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.35 | 0.31 | 0.32 | 0.31 | 0.34 | 0.35 | 0.35 | 0.34 | 0.35 | 0.36 | 0.35 | 0.34 | 0.33 | 0.30 | 0.29 | 0.28 | 0.29 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -0.05 | -0.30 | -0.18 | -0.81 | -0.05 | -0.30 |
| 2013 | 0.22 | 0.60 | 0.08 | 1.01 | -0.71 | 0.60 | 0.08 |
| 2014 | 0.27 | 2.15 | 1.67 | 2.15 | 0.22 | 2.15 | 1.67 |
| 2015 | 0.61 | 1.88 | 1.58 | 0.68 | -0.47 | 1.88 | 1.58 |
| 2016 | 0.05 | -2.66 | -2.94 | -2.13 | -3.44 | -2.66 | -2.94 |
| 2017 | 0.35 | 2.00 | 1.69 | 0.28 | -1.09 | 2.00 | 1.69 |
| 2018 | 0.41 | 1.45 | 1.15 | -0.12 | -1.45 | 1.45 | 1.15 |
| 2019 | 0.48 | -0.36 | -0.63 | 0.39 | -0.69 | -0.36 | -0.63 |
| 2020 | 0.47 | 0.78 | 0.59 | 0.94 | 0.21 | 0.78 | 0.59 |
| 2021 | 0.46 | 0.91 | 0.67 | -0.55 | -1.58 | 0.91 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -62% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.31% against 1.20%).
- Against the market: long side 1.06% a year (Sharpe 0.87), short side 0.12% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 8.75%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.09 | 0.29 |
| mid | 59% | 0.70% | 0.66 | 0.32 |
| high | 35% | 0.42% | 0.38 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.092% | -7.7% | 2127 |
| CYBX@2004-01-02 | LIVN | 0.085% | 7.1% | 2408 |
| SHOP@2015-05-21 | SHOP | 0.053% | 4.5% | 1407 |
| OCZ@2010-04-23 | OCZ | -0.045% | -3.8% | 57 |
| HUBS@2014-10-09 | HUBS | 0.041% | 3.5% | 1483 |
| TITN@2007-12-06 | TITN | 0.040% | 3.4% | 1043 |
| WLL@2004-01-02 | WLL | 0.038% | 3.2% | 1931 |
| ENDP@2004-01-02 | ENDP | -0.037% | -3.1% | 1797 |
| TRUP@2014-07-18 | TRUP | 0.034% | 2.8% | 946 |
| MOV@2004-01-02 | MOV | -0.034% | -2.8% | 2408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.10821 | 5.6% | 0.6032% | 5.0% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01384 | 23.0% | -0.3188% | -2.7% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04134 | 7.3% | 0.3023% | 2.5% |  |
| 2012-07-02 | CYBX@2004-01-02 | CYBX | 0.06702 | 4.5% | 0.3012% | 2.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.01889 | -15.2% | 0.2867% | 2.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02584 | 11.0% | -0.2840% | -2.4% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | 0.04266 | 6.6% | 0.2827% | 2.4% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | -0.03544 | 7.9% | -0.2812% | -2.4% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.03628 | 7.6% | -0.2763% | -2.3% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.00915 | 30.1% | -0.2759% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -188% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.49% against 0.35%).
- Against the market: long side 0.87% a year (Sharpe 0.59), short side -0.53% (Sharpe -0.30; positive = its names lagged the market); long share 253%. Raw: long 8.57%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.02% | 0.02 | 0.29 |
| mid | 77% | 0.27% | 0.26 | 0.32 |
| high | 18% | 0.06% | 0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.187% | -53.2% | 1420 |
| TITN@2007-12-06 | TITN | 0.081% | 22.9% | 603 |
| BBBY@2004-01-02 | BBBY | -0.066% | -18.8% | 1478 |
| CONN@2004-01-02 | CONN | 0.061% | 17.4% | 1285 |
| KMX@2004-01-02 | KMX | 0.058% | 16.6% | 1602 |
| LE@2014-04-07 | LE | 0.058% | 16.5% | 1150 |
| OXM@2004-01-02 | OXM | -0.056% | -15.8% | 1568 |
| CYBX@2004-01-02 | LIVN | 0.055% | 15.6% | 1509 |
| CIEN@2004-01-02 | CIEN | 0.049% | 13.9% | 1603 |
| AZZ@2004-01-02 | AZZ | -0.046% | -13.0% | 1434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00362 | 134.8% | -0.4886% | -13.9% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.08472 | 5.6% | 0.4722% | 13.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00508 | 92.7% | -0.4708% | -13.4% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.06115 | -6.9% | 0.4214% | 12.0% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05008 | 7.3% | 0.3662% | 10.4% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00637 | 57.4% | -0.3655% | -10.4% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05651 | -6.4% | -0.3608% | -10.3% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00860 | 40.2% | 0.3459% | 9.9% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | 0.05057 | 6.6% | 0.3351% | 9.5% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.05845 | 5.7% | -0.3328% | -9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.39 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **30,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
