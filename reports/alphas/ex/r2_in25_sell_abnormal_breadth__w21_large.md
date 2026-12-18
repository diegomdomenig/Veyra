# r2_in25_sell_abnormal_breadth__w21_large

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 21 sessions, traded in the more liquid half only.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.01** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5084% / 13% / 313% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -1.26 |
| IC t-stat (Newey-West, 10 lags) | -4.19 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | -0.0023 / -2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.77 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | 0.13 |
| residual Sharpe after momentum and reversal | 0.19 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.22 |
| rank IC x 100 | -0.31 | -0.28 |
| IC t-stat | -4.19 | -3.68 |
| P&L t-stat, gross, unsmoothed | 0.05 | 0.41 |
| Sharpe, gross, best-net half-life | -0.03 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.01 | **0.19** | -0.12 | -0.00 | 0.16 |
| unsmoothed (h0) | 0.01 | 0.19 | -0.12 | -0.00 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.07 | -0.22 | 0.01 | 0.04 | -0.04 | -0.61 | 0.01 | -0.31 | -0.07 | 0.23 | 0.20 | 0.24 | 0.20 | -0.25 | 0.41 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | 0.01 | -2.52% | 2.29% | 18.2% |
| 2 | -1.31 | -0.08 | -1.88% | 1.51% | 12.0% |
| 5 | -1.07 | -0.09 | -1.55% | 1.17% | 9.3% |
| 10 | -0.91 | -0.13 | -1.36% | 0.91% | 7.2% |
| 20 | -0.76 | -0.18 | -1.21% | 0.68% | 5.4% |
| 40 | -0.56 | -0.11 | -0.95% | 0.51% | 4.1% |
| 60 | -0.42 | -0.03 | -0.74% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.29 | -0.25 | -0.21 | -0.24 | -0.24 | -0.23 | -0.21 | -0.19 | -0.24 | -0.24 | -0.23 | -0.22 | -0.21 | -0.20 | -0.21 | -0.21 | -0.21 | -0.25 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.48 | -1.21 | 0.48 | -1.21 | -1.19 | -1.61 |
| 2013 | -0.10 | -0.89 | -3.40 | -0.89 | -3.40 | -0.05 | -0.60 |
| 2014 | -0.68 | -1.07 | -3.51 | -1.07 | -3.51 | -0.89 | -1.45 |
| 2015 | -0.54 | -1.63 | -3.80 | -1.63 | -3.80 | -1.93 | -2.39 |
| 2016 | -0.02 | -0.04 | -2.09 | -0.04 | -2.09 | 0.99 | 0.59 |
| 2017 | -0.31 | 0.01 | -2.34 | 0.01 | -2.34 | -0.60 | -1.08 |
| 2018 | -0.35 | 1.41 | -0.44 | 1.41 | -0.44 | 0.92 | 0.43 |
| 2019 | -0.21 | 0.54 | -1.69 | 0.54 | -1.69 | 1.29 | 0.86 |
| 2020 | -0.29 | 0.60 | -0.50 | 0.60 | -0.50 | 0.02 | -0.24 |
| 2021 | -0.29 | -0.28 | -1.72 | -0.28 | -1.72 | 0.51 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.01

- Top 1% of name-days: 5084% of the gross P&L (13% of the absolute contributions); top 10 names: 313%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.17% against 0.02%).
- Against the market: long side 0.14% a year (Sharpe 0.08), short side -0.10% (Sharpe -0.05; positive = its names lagged the market); long share 368%. Raw: long 7.99%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -1186% | -0.25% | -0.29 | 0.31 |
| high | 1286% | 0.27% | 0.22 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.103% | -491.3% | 2249 |
| NFX@2004-01-02 |  | 0.070% | 336.6% | 1801 |
| AMBA@2012-10-10 | AMBA | 0.069% | 331.7% | 1374 |
| AVII@2004-01-02 | SRPT | -0.067% | -322.2% | 2225 |
| CD@2004-01-02 | CAR | 0.059% | 283.1% | 2220 |
| NVTA@2015-02-12 | NVTA | -0.057% | -272.1% | 699 |
| TER@2004-01-02 | TER | 0.050% | 237.9% | 2517 |
| BBY@2004-01-02 | BBY | -0.046% | -218.6% | 2517 |
| CLR@2007-05-15 | CLR | 0.046% | 218.1% | 2517 |
| NXST@2004-01-02 | NXST | 0.044% | 209.7% | 1590 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00568 | 134.8% | -0.7659% | -366.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00300 | 199.7% | -0.5991% | -287.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00534 | 92.7% | -0.4955% | -237.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00585 | 67.9% | -0.3974% | -190.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00617 | -60.0% | 0.3703% | 177.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00276 | 97.6% | 0.2695% | 129.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00270 | -92.8% | -0.2502% | -119.9% | yes |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00559 | -44.3% | 0.2478% | 118.7% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00550 | 43.4% | 0.2391% | 114.5% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00542 | -42.1% | 0.2281% | 109.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.15 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **54,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
