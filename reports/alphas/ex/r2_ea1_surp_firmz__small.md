# r2_ea1_surp_firmz__small

EA1 main score on releases by the less liquid half of the universe (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -85% / 15% / -30% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / -0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.14 |
| residual Sharpe after momentum and reversal | 0.27 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.34 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 1.89 | 2.18 |
| P&L t-stat, gross, unsmoothed | -0.08 | -0.41 |
| Sharpe, gross, best-net half-life | 0.37 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.27** | 0.13 | -0.00 | 0.10 |
| unsmoothed (h0) | -0.03 | -0.08 | 0.08 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | -0.09 | -0.00 | 0.04 | -0.05 | 0.27 | -0.01 | 0.08 | 0.11 | -0.14 | -0.12 | 0.06 | -0.04 | 0.07 | 0.13 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.03 | -2.25% | 1.95% | 15.5% |
| 2 | -1.04 | -0.28 | -2.04% | 1.24% | 9.9% |
| 5 | -0.80 | -0.20 | -1.45% | 0.84% | 6.7% |
| 10 | -0.49 | -0.02 | -0.87% | 0.61% | 4.8% |
| 20 | -0.22 | 0.16 | -0.41% | 0.47% | 3.8% |
| 40 | -0.02 | 0.32 | -0.03% | 0.40% | 3.2% |
| 60 | 0.06 | 0.37 | 0.11% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.06 | 0.08 | 0.07 | 0.07 | 0.08 | 0.08 | 0.09 | 0.11 | 0.14 | 0.14 | 0.13 | 0.10 | 0.10 | 0.13 | 0.13 | 0.11 | 0.09 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.19 | -0.38 | -0.16 | -0.69 | -0.19 | -0.38 |
| 2013 | 0.32 | 0.38 | -0.05 | 2.20 | 1.05 | 0.38 | -0.05 |
| 2014 | 0.11 | -0.23 | -0.65 | 0.95 | -0.49 | -0.23 | -0.65 |
| 2015 | 0.31 | 1.23 | 0.91 | 1.24 | 0.25 | 1.23 | 0.91 |
| 2016 | 0.15 | -1.12 | -1.44 | -0.58 | -1.68 | -1.12 | -1.44 |
| 2017 | 0.31 | 0.94 | 0.60 | 1.11 | 0.00 | 0.94 | 0.60 |
| 2018 | 0.06 | 1.08 | 0.70 | -0.94 | -2.10 | 1.08 | 0.70 |
| 2019 | -0.43 | -1.85 | -2.19 | -3.22 | -4.24 | -1.85 | -2.19 |
| 2020 | -0.10 | 0.76 | 0.46 | -1.24 | -2.02 | 0.76 | 0.46 |
| 2021 | 0.38 | 2.62 | 2.32 | 1.41 | 0.37 | 2.62 | 2.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -85% of the gross P&L (15% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.62% against 0.72%).
- Against the market: long side 1.26% a year (Sharpe 0.66), short side -0.56% (Sharpe -0.29; positive = its names lagged the market); long share 179%. Raw: long 9.02%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.54% | 0.32 | 0.61 |
| mid | 36% | 0.26% | 0.21 | 0.34 |
| high | -11% | -0.08% | -0.60 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.125% | -17.4% | 2366 |
| OCZ@2010-04-23 | OCZ | -0.077% | -10.7% | 57 |
| NITE@2004-01-02 | KCG | -0.071% | -9.8% | 32 |
| MIND@2004-01-02 | MIND | -0.063% | -8.8% | 349 |
| MED@2004-01-02 | MED | 0.059% | 8.3% | 2373 |
| ABM@2004-01-02 | ABM | 0.059% | 8.2% | 2404 |
| MGNX@2013-10-10 | MGNX | 0.055% | 7.7% | 1676 |
| CYBX@2004-01-02 | LIVN | -0.054% | -7.6% | 2404 |
| RCPT@2013-05-09 |  | -0.054% | -7.5% | 330 |
| PJC@2004-01-02 | PIPR | 0.051% | 7.1% | 2375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.15679 | 6.3% | 0.9854% | 13.7% |  |
| 2012-06-21 | PEGA@2004-01-02 | PEGA | 0.15268 | -5.9% | -0.9066% | -12.6% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.02874 | 30.1% | -0.8664% | -12.1% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.14619 | -5.0% | 0.7371% | 10.3% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.14564 | 4.6% | -0.6663% | -9.3% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.01027 | -62.8% | -0.6452% | -9.0% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.02754 | 23.0% | -0.6341% | -8.8% |  |
| 2012-07-06 | PEGA@2004-01-02 | PEGA | 0.07583 | -8.3% | -0.6270% | -8.7% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.06419 | -9.4% | -0.6018% | -8.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00233 | 230.9% | 0.5382% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 877% of the gross P&L (15% of the absolute contributions); top 10 names: 322%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.06% against -0.06%).
- Against the market: long side 1.35% a year (Sharpe 0.54), short side -1.42% (Sharpe -0.56; positive = its names lagged the market); long share -1873%. Raw: long 9.11%, short -9.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 426% | -0.25% | -0.13 | 0.63 |
| mid | -317% | 0.19% | 0.13 | 0.33 |
| high | -9% | 0.01% | 0.05 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AZZ@2004-01-02 | AZZ | -0.139% | 235.8% | 1434 |
| WOR@2004-01-02 | WOR | 0.126% | -214.8% | 1381 |
| VRA@2010-10-21 | VRA | -0.109% | 185.9% | 1105 |
| ZUMZ@2005-05-06 | ZUMZ | 0.109% | -185.1% | 1447 |
| RECN@2004-01-02 | RGP | -0.105% | 178.7% | 1386 |
| MMYT@2010-08-12 | MMYT | 0.087% | -147.5% | 837 |
| PEGA@2004-01-02 | PEGA | 0.086% | -145.4% | 1317 |
| MIND@2004-01-02 | MIND | -0.083% | 141.0% | 162 |
| MW@2004-01-02 | TLRD | -0.081% | 137.6% | 522 |
| SGH@2017-05-24 | SGH | -0.080% | 136.0% | 546 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.15228 | 6.3% | 0.9570% | -162.8% |  |
| 2012-06-21 | PEGA@2004-01-02 | PEGA | 0.14522 | -5.9% | -0.8623% | 146.7% |  |
| 2020-10-16 | NAV@2004-01-02 | NAV | -0.03425 | 22.9% | -0.7833% | 133.3% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.14923 | 4.6% | -0.6828% | 116.2% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.13437 | -5.0% | 0.6775% | -115.3% |  |
| 2020-10-14 | NAV@2004-01-02 | NAV | -0.03352 | -19.0% | 0.6378% | -108.5% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.02470 | 23.0% | -0.5689% | 96.8% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.08321 | 6.7% | 0.5550% | -94.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01905 | 27.8% | -0.5291% | 90.0% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.05609 | -9.4% | -0.5259% | 89.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.23 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **12,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
