# r2_ps2_rev_three_leg__leg_c_top

__leg_c within the more liquid half.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.24** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.26 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 15% / -2% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 21.8% |
| cost-model cost a year | 4.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.57% / 1.07% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.03 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.95 | 0.61 |
| residual Sharpe after momentum and reversal | 1.05 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.03 |
| rank IC x 100 | 0.14 | 0.15 |
| IC t-stat | 1.72 | 1.35 |
| P&L t-stat, gross, unsmoothed | 2.42 | 1.70 |
| Sharpe, gross, best-net half-life | 0.99 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.05 |
| best-net half-life | 10 | 10 |
| style R² | 0.45 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.24 | **1.05** | -0.08 | 0.47 | 0.46 |
| unsmoothed (h0) | 0.95 | 0.66 | -0.04 | 0.40 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.24 | 0.01 | -0.12 | 0.10 | 0.22 | -0.25 | -0.55 | -0.15 | -0.18 | 0.13 | 0.23 | 0.19 | 0.17 | -0.07 | 0.45 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.03 | 0.95 | -8.13% | 10.43% | 82.8% |
| 2 | -1.06 | 1.23 | -2.76% | 5.74% | 45.6% |
| 5 | -0.32 | 1.24 | -0.84% | 3.85% | 30.6% |
| 10 | -0.13 | 0.99 | -0.35% | 2.75% | 21.8% |
| 20 | -0.15 | 0.64 | -0.41% | 1.92% | 15.3% |
| 40 | -0.16 | 0.38 | -0.46% | 1.35% | 10.7% |
| 60 | -0.15 | 0.29 | -0.46% | 1.10% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.11 | 0.10 | 0.15 | 0.15 | -0.02 | 0.03 | 0.01 | 0.11 | 0.13 | 0.05 | 0.01 | -0.07 | -0.03 | -0.03 | -0.05 | 0.00 | -0.10 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.15 | -0.19 | 2.62 | -3.88 | 2.07 | 0.49 |
| 2013 | 0.63 | 3.00 | 0.26 | 3.08 | -4.36 | 2.34 | 0.49 |
| 2014 | -0.22 | 0.03 | -1.97 | -1.42 | -6.95 | -0.42 | -1.85 |
| 2015 | 0.38 | 1.05 | -0.76 | 1.54 | -3.56 | 0.32 | -0.91 |
| 2016 | 0.03 | 0.88 | -1.06 | 1.13 | -3.85 | 0.56 | -0.82 |
| 2017 | 0.31 | 1.07 | -1.31 | 1.97 | -4.88 | 0.37 | -1.22 |
| 2018 | -0.26 | -0.31 | -2.46 | -0.91 | -7.32 | -0.15 | -1.57 |
| 2019 | -0.03 | 2.86 | 0.76 | -0.05 | -6.07 | 2.91 | 1.47 |
| 2020 | 0.38 | 1.45 | 0.64 | 2.43 | 0.49 | 1.01 | 0.39 |
| 2021 | -0.28 | 1.62 | 0.40 | -0.26 | -3.12 | 1.72 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.24

- Top 1% of name-days: 71% of the gross P&L (15% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.25% against 3.27%).
- Against the market: long side 1.85% a year (Sharpe 0.87), short side 1.42% (Sharpe 0.66; positive = its names lagged the market); long share 57%. Raw: long 9.72%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.26 | 0.00 |
| mid | 50% | 1.62% | 1.27 | 0.35 |
| high | 50% | 1.64% | 0.83 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.100% | -3.1% | 2327 |
| PBYI@2012-10-19 | PBYI | -0.091% | -2.8% | 1950 |
| GME@2004-01-02 | GME | 0.081% | 2.5% | 2283 |
| PKw@2016-12-13 | PK | -0.052% | -1.6% | 1026 |
| DVN@2004-01-02 | DVN | -0.050% | -1.5% | 2517 |
| BMRN@2004-01-02 | BMRN | 0.050% | 1.5% | 2517 |
| SIG@2004-11-16 | SIG | 0.049% | 1.5% | 2517 |
| ONNN@2004-01-02 | ON | 0.048% | 1.5% | 2517 |
| MUR@2004-01-02 | MUR | 0.047% | 1.4% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.047% | -1.4% | 518 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00216 | 199.7% | -0.4307% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00373 | 103.9% | 0.3877% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00259 | 140.1% | 0.3627% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00094 | 295.4% | -0.2784% | -0.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00290 | 77.5% | 0.2248% | 0.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00417 | 46.8% | 0.1952% | 0.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00302 | -64.0% | -0.1936% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00265 | 65.5% | -0.1733% | -0.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00301 | 57.4% | 0.1727% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00180 | 95.2% | -0.1710% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.56% against 2.55%).
- Against the market: long side 1.31% a year (Sharpe 0.61), short side 1.26% (Sharpe 0.58; positive = its names lagged the market); long share 51%. Raw: long 9.18%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 49% | 1.26% | 0.97 | 0.34 |
| high | 51% | 1.30% | 0.67 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -2.3% | 2249 |
| AVII@2004-01-02 | SRPT | -0.050% | -2.0% | 2224 |
| MELI@2007-08-10 | MELI | -0.048% | -1.9% | 2517 |
| TDSC@2004-01-02 | DDD | -0.047% | -1.8% | 1798 |
| LAZ@2005-05-05 | LAZ | 0.046% | 1.8% | 1653 |
| CRZO@2004-01-02 |  | 0.046% | 1.8% | 2007 |
| PENN@2004-01-02 | PENN | 0.046% | 1.8% | 1543 |
| SFIX@2017-11-17 | SFIX | 0.045% | 1.8% | 795 |
| GBT@2015-08-12 | GBT | 0.043% | 1.7% | 941 |
| BC@2004-01-02 | BC | 0.043% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00241 | 134.8% | 0.3250% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00160 | 199.7% | -0.3189% | -1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00317 | 99.8% | -0.3165% | -1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00276 | 92.7% | -0.2561% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2340% | 0.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00339 | 67.9% | -0.2303% | -0.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00302 | 71.9% | -0.2175% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00192 | 98.0% | 0.1883% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00133 | 140.1% | 0.1866% | 0.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00264 | 61.9% | 0.1634% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.25 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **78,031**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
