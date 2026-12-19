# r2_fq66_value_remeasured_composite__xold_big

__xold in the 1,000 largest names by previous-close market cap only.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.30 |
| residual Sharpe after momentum and reversal | 0.83 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.30 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 0.65 | 1.17 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.92 |
| Sharpe, gross, best-net half-life | 0.32 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.52 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.83** | -0.26 | -0.04 | 0.36 |
| unsmoothed (h0) | 0.38 | 0.83 | -0.26 | -0.04 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.06 | -0.28 | 0.02 | 0.05 | -0.11 | -0.57 | 0.14 | -0.43 | -0.02 | 0.38 | 0.21 | 0.36 | 0.16 | -0.39 | 0.52 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.38 | -0.47% | 0.96% | 7.6% |
| 2 | -0.03 | 0.32 | -0.06% | 0.44% | 3.5% |
| 5 | -0.03 | 0.26 | -0.07% | 0.33% | 2.6% |
| 10 | -0.05 | 0.23 | -0.09% | 0.28% | 2.3% |
| 20 | -0.06 | 0.20 | -0.11% | 0.25% | 2.0% |
| 40 | -0.06 | 0.20 | -0.12% | 0.23% | 1.9% |
| 60 | -0.06 | 0.20 | -0.11% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.02 | 0.04 | 0.04 | 0.03 | 0.03 | 0.02 | 0.01 | 0.01 | 0.02 | 0.01 | 0.02 | 0.02 | 0.03 | 0.02 | 0.01 | 0.02 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.93 | -1.85 | -0.93 | -1.85 | -0.95 | -1.47 |
| 2013 | 0.24 | 0.80 | -0.23 | 0.80 | -0.23 | 0.70 | 0.11 |
| 2014 | 0.28 | 0.47 | -0.50 | 0.47 | -0.50 | 0.40 | -0.15 |
| 2015 | 0.03 | -0.20 | -0.89 | -0.20 | -0.89 | -0.32 | -0.71 |
| 2016 | 0.35 | 1.76 | 1.12 | 1.76 | 1.12 | 1.63 | 1.25 |
| 2017 | 0.06 | -0.51 | -1.21 | -0.51 | -1.21 | -0.54 | -0.93 |
| 2018 | 0.09 | 1.67 | 0.97 | 1.67 | 0.97 | 1.61 | 1.21 |
| 2019 | -0.21 | 0.11 | -0.55 | 0.11 | -0.55 | 0.17 | -0.21 |
| 2020 | -0.70 | -0.64 | -1.03 | -0.64 | -1.03 | -0.73 | -0.96 |
| 2021 | 0.34 | 1.77 | 1.24 | 1.77 | 1.24 | 1.74 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 96% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.65% against 0.74%).
- Against the market: long side 0.24% a year (Sharpe 0.11), short side 0.51% (Sharpe 0.21; positive = its names lagged the market); long share 32%. Raw: long 8.12%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.12% | 0.45 | 0.03 |
| mid | 15% | 0.11% | 0.13 | 0.33 |
| high | 69% | 0.51% | 0.34 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.084% | -11.3% | 2478 |
| KLAC@2004-01-02 | KLAC | 0.069% | 9.2% | 2517 |
| MU@2004-01-02 | MU | -0.061% | -8.2% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.058% | -7.8% | 2517 |
| GME@2004-01-02 | GME | 0.057% | 7.6% | 1440 |
| MGG@2004-01-02 | MGM | -0.056% | -7.5% | 2517 |
| MCO@2004-01-02 | MCO | 0.056% | 7.5% | 2517 |
| TER@2004-01-02 | TER | 0.055% | 7.4% | 2517 |
| TMO@2004-01-02 | TMO | -0.055% | -7.4% | 2517 |
| HLF@2004-12-16 | HLF | 0.055% | 7.4% | 2491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-06 | TPX@2004-01-02 | TPX | 0.00353 | -48.7% | -0.1723% | -2.3% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00359 | -46.9% | 0.1683% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00120 | 134.8% | 0.1620% | 2.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00216 | 71.9% | 0.1554% | 2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00153 | 99.8% | 0.1529% | 2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00156 | 98.0% | -0.1528% | -2.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00186 | 74.3% | 0.1379% | 1.9% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00206 | 66.3% | 0.1365% | 1.8% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | -0.00379 | 35.8% | -0.1356% | -1.8% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | -0.00289 | -45.8% | 0.1325% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **79,347**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
