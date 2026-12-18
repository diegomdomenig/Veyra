# r2_fs42_bb_price_anchor__q1

As the main score, anchor from the latest quarter only.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / -0.43% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.39 |
| residual Sharpe after momentum and reversal | 0.28 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.40 |
| rank IC x 100 | 0.00 | -0.03 |
| IC t-stat | 0.02 | -0.44 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.32 |
| Sharpe, gross, best-net half-life | 0.33 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.11 |
| best-net half-life | 2 | 5 |
| style R² | 0.37 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.28** | -0.33 | 0.39 | 0.34 |
| unsmoothed (h0) | 0.40 | 0.28 | -0.33 | 0.39 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.25 | -0.06 | -0.10 | 0.05 | 0.14 | -0.43 | -0.30 | -0.15 | -0.19 | 0.21 | 0.25 | 0.25 | 0.22 | -0.08 | 0.37 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.40 | -0.62% | 1.78% | 14.1% |
| 2 | -0.02 | 0.33 | -0.05% | 0.93% | 7.4% |
| 5 | -0.04 | 0.25 | -0.13% | 0.70% | 5.5% |
| 10 | -0.14 | 0.12 | -0.43% | 0.57% | 4.5% |
| 20 | -0.24 | -0.01 | -0.76% | 0.48% | 3.8% |
| 40 | -0.27 | -0.06 | -0.85% | 0.40% | 3.2% |
| 60 | -0.29 | -0.09 | -0.90% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.00 | -0.01 | -0.04 | -0.04 | -0.04 | -0.06 | -0.06 | -0.09 | -0.06 | -0.07 | -0.08 | -0.10 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.86 | 1.06 | 1.86 | 1.06 | 1.82 | 1.36 |
| 2013 | -0.08 | 0.20 | -0.73 | 0.20 | -0.73 | -0.20 | -0.74 |
| 2014 | 0.12 | 0.08 | -0.76 | 0.08 | -0.76 | -0.05 | -0.54 |
| 2015 | -0.30 | -0.59 | -1.21 | -0.59 | -1.21 | -0.87 | -1.23 |
| 2016 | 0.09 | -0.08 | -0.85 | -0.08 | -0.85 | -0.28 | -0.73 |
| 2017 | 0.09 | 0.26 | -0.48 | 0.26 | -0.48 | 0.40 | -0.04 |
| 2018 | -0.21 | -1.40 | -2.02 | -1.40 | -2.02 | -1.41 | -1.77 |
| 2019 | 0.25 | 1.57 | 0.85 | 1.57 | 0.85 | 1.62 | 1.21 |
| 2020 | 0.01 | 0.97 | 0.67 | 0.97 | 0.67 | 1.09 | 0.89 |
| 2021 | -0.18 | 0.67 | 0.10 | 0.67 | 0.10 | 0.54 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.42% against 1.41%).
- Against the market: long side 1.74% a year (Sharpe 0.63), short side -0.34% (Sharpe -0.12; positive = its names lagged the market); long share 125%. Raw: long 9.62%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -49% | -0.70% | -0.49 | 0.21 |
| mid | 57% | 0.80% | 0.46 | 0.31 |
| high | 93% | 1.31% | 0.50 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.153% | 10.9% | 1940 |
| EBAY@2004-01-02 | EBAY | 0.129% | 9.2% | 1359 |
| VSI@2009-10-28 | VSI | -0.119% | -8.5% | 400 |
| GTLS@2006-07-26 | GTLS | -0.107% | -7.6% | 74 |
| LUK@2004-01-02 | JEF | 0.105% | 7.4% | 652 |
| AAWW@2006-05-31 | AAWW | -0.103% | -7.3% | 1654 |
| UEIC@2004-01-02 | UEIC | -0.100% | -7.1% | 2004 |
| TEL@2007-07-02 | TEL | 0.098% | 7.0% | 1662 |
| CFR@2004-01-02 | CFR | 0.098% | 7.0% | 1405 |
| NTRS@2004-01-02 | NTRS | 0.096% | 6.8% | 1387 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01304 | 51.9% | 0.6765% | 4.8% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01431 | 46.9% | -0.6711% | -4.8% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01497 | 35.8% | 0.5360% | 3.8% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00764 | 59.8% | 0.4568% | 3.2% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00887 | -51.4% | -0.4556% | -3.2% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | 0.01330 | 33.9% | 0.4515% | 3.2% |  |
| 2021-02-09 | SYMC@2004-01-02 | NLOK | -0.05725 | 7.2% | -0.4107% | -2.9% |  |
| 2020-03-19 | MTG@2004-01-02 | MTG | 0.01590 | 25.2% | 0.4008% | 2.8% |  |
| 2020-03-19 | BHE@2004-01-02 | BHE | 0.01803 | 22.1% | 0.3985% | 2.8% |  |
| 2020-03-13 | AAON@2004-01-02 | AAON | -0.01508 | 26.2% | -0.3958% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.06 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **57,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
