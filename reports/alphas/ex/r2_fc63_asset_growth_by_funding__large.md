# r2_fc63_asset_growth_by_funding__large

The main in the larger half by market cap (previous session); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.16 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.24 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 222% / 18% / -50% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.24 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.33 | -0.24 |
| residual Sharpe after momentum and reversal | -0.16 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.17 |
| rank IC x 100 | 0.12 | 0.15 |
| IC t-stat | 2.27 | 2.18 |
| P&L t-stat, gross, unsmoothed | -0.97 | -0.69 |
| Sharpe, gross, best-net half-life | -0.27 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.27 | **-0.16** | -0.03 | -0.06 | 0.02 |
| unsmoothed (h0) | -0.33 | -0.28 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | -0.28 | 0.09 | 0.03 | -0.24 | -0.10 | 0.13 | -0.10 | 0.13 | 0.06 | 0.03 | 0.30 | -0.04 | -0.13 | 0.21 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.33 | -1.60% | 0.66% | 5.3% |
| 2 | -0.69 | -0.36 | -1.42% | 0.44% | 3.5% |
| 5 | -0.69 | -0.38 | -1.41% | 0.38% | 3.0% |
| 10 | -0.66 | -0.37 | -1.36% | 0.34% | 2.7% |
| 20 | -0.64 | -0.36 | -1.28% | 0.31% | 2.4% |
| 40 | -0.59 | -0.32 | -1.17% | 0.28% | 2.2% |
| 60 | -0.53 | -0.27 | -1.04% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.11 | 0.11 | 0.12 | 0.10 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.10 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.83 | -1.17 | -1.05 | -1.63 | -0.83 | -1.17 |
| 2013 | -0.26 | -1.07 | -1.37 | -1.33 | -1.83 | -1.07 | -1.37 |
| 2014 | 0.08 | 0.19 | -0.12 | -0.13 | -0.63 | 0.19 | -0.12 |
| 2015 | 0.28 | 0.38 | 0.11 | 0.75 | 0.26 | 0.38 | 0.11 |
| 2016 | 0.10 | 0.43 | 0.14 | 0.51 | 0.01 | 0.43 | 0.14 |
| 2017 | 0.39 | 0.08 | -0.31 | 0.23 | -0.39 | 0.08 | -0.31 |
| 2018 | -0.04 | -2.48 | -2.76 | -2.33 | -2.78 | -2.48 | -2.76 |
| 2019 | -0.04 | -1.15 | -1.41 | -0.77 | -1.22 | -1.15 | -1.41 |
| 2020 | -0.05 | -0.93 | -1.15 | -0.88 | -1.23 | -0.93 | -1.15 |
| 2021 | 0.72 | 1.80 | 1.61 | 1.18 | 0.85 | 1.80 | 1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.27

- Top 1% of name-days: 222% of the gross P&L (18% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.45% against -0.53%).
- Against the market: long side 0.43% a year (Sharpe 0.15), short side -0.96% (Sharpe -0.31; positive = its names lagged the market); long share -81%. Raw: long 8.30%, short -8.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | 0.17% | 0.66 | 0.03 |
| mid | -6% | 0.03% | 0.03 | 0.33 |
| high | 138% | -0.73% | -0.45 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.182% | 34.4% | 2478 |
| ALGN@2004-01-02 | ALGN | 0.169% | -31.9% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.132% | -25.0% | 1775 |
| ANET@2014-06-06 | ANET | 0.128% | -24.2% | 1611 |
| TTD@2016-09-21 | TTD | 0.121% | -22.8% | 900 |
| W@2014-10-02 | W | -0.111% | 20.9% | 1543 |
| AMD@2004-01-02 | AMD | 0.107% | -20.1% | 1450 |
| EPAM@2012-02-08 | EPAM | 0.105% | -19.7% | 1698 |
| TDG@2006-03-15 | TDG | -0.104% | 19.7% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.101% | 19.0% | 855 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00439 | -59.7% | 0.2619% | -4.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00372 | -66.0% | 0.2456% | -4.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00435 | 55.4% | -0.2406% | 4.5% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.00506 | -44.6% | 0.2259% | -4.3% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00415 | -50.5% | 0.2095% | -4.0% |  |
| 2013-02-21 | PAY@2005-04-29 | PAY | -0.00486 | -42.8% | 0.2082% | -3.9% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.00627 | 32.4% | 0.2028% | -3.8% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | 0.00673 | -29.3% | -0.1970% | 3.7% |  |
| 2020-03-24 | CVNA@2017-04-28 | CVNA | -0.00454 | 43.0% | -0.1956% | 3.7% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.00632 | -30.6% | -0.1932% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 219% of the gross P&L (12% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.51% against -0.68%).
- Against the market: long side 0.33% a year (Sharpe 0.10), short side -1.02% (Sharpe -0.30; positive = its names lagged the market); long share -49%. Raw: long 8.22%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | 0.15% | 0.41 | 0.03 |
| mid | 9% | -0.06% | -0.05 | 0.33 |
| high | 113% | -0.77% | -0.45 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.218% | 31.9% | 2238 |
| AMD@2004-01-02 | AMD | 0.150% | -21.9% | 1199 |
| ALGN@2004-01-02 | ALGN | 0.138% | -20.2% | 2353 |
| TTD@2016-09-21 | TTD | 0.130% | -19.0% | 895 |
| VEEV@2013-10-16 | VEEV | 0.122% | -17.9% | 1775 |
| W@2014-10-02 | W | -0.107% | 15.6% | 1496 |
| ANET@2014-06-06 | ANET | 0.107% | -15.6% | 1611 |
| PANW@2012-07-20 | PANW | -0.103% | 15.0% | 2008 |
| CVNA@2017-04-28 | CVNA | -0.102% | 14.9% | 855 |
| EPAM@2012-02-08 | EPAM | 0.099% | -14.5% | 1696 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.00585 | -47.8% | -0.2801% | 4.1% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | 0.00470 | -57.8% | -0.2714% | 4.0% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00528 | -50.5% | 0.2666% | -3.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00395 | -66.0% | 0.2608% | -3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00255 | 98.0% | -0.2494% | 3.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00431 | 54.5% | -0.2349% | 3.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00206 | 112.2% | -0.2308% | 3.4% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.00469 | -47.8% | -0.2241% | 3.3% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00390 | 56.9% | -0.2222% | 3.3% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00372 | -59.7% | 0.2218% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.24 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **88,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
