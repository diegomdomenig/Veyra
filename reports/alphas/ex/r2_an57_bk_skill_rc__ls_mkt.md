# r2_an57_bk_skill_rc__ls_mkt

As ls, market + style neutralisation.

Family AN, catalogue idea AN57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.51 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.51 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 23% / 49% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.92.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.57 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.48 | 0.53 |
| residual Sharpe after momentum and reversal | 0.51 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.61 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 1.01 | 1.02 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.82 |
| Sharpe, gross, best-net half-life | 0.48 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.07 |
| best-net half-life | 2 | 5 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.48 | **0.51** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.49 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.06 | -0.02 | -0.02 | -0.02 | -0.02 | 0.01 | -0.03 | 0.02 | 0.02 | -0.00 | -0.00 | 0.02 | -0.04 | 0.01 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.48 | -0.70% | 1.39% | 11.0% |
| 2 | -0.23 | 0.48 | -0.43% | 1.08% | 8.6% |
| 5 | -0.27 | 0.38 | -0.47% | 0.90% | 7.2% |
| 10 | -0.44 | 0.15 | -0.74% | 0.74% | 5.9% |
| 20 | -0.66 | -0.12 | -1.01% | 0.58% | 4.6% |
| 40 | -0.88 | -0.38 | -1.26% | 0.46% | 3.6% |
| 60 | -0.97 | -0.50 | -1.36% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.04 | 0.04 | 0.01 | 0.02 | 0.01 | -0.01 | -0.01 | -0.02 | -0.02 | -0.03 | -0.04 | -0.04 | -0.02 | -0.01 | -0.02 | -0.03 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.33 | -1.02 | -0.30 | -1.11 | -0.33 | -1.02 |
| 2013 | -0.03 | 0.38 | -0.48 | 0.96 | -0.05 | 0.38 | -0.48 |
| 2014 | 0.10 | 2.00 | 1.21 | 1.79 | 0.89 | 2.00 | 1.21 |
| 2015 | -0.14 | 0.37 | -0.39 | 0.94 | 0.03 | 0.37 | -0.39 |
| 2016 | 0.11 | 0.31 | -0.46 | 0.05 | -0.84 | 0.31 | -0.46 |
| 2017 | 0.28 | 1.12 | 0.42 | 1.10 | 0.25 | 1.12 | 0.42 |
| 2018 | 0.12 | 1.15 | 0.39 | 0.92 | 0.01 | 1.15 | 0.39 |
| 2019 | -0.13 | -0.42 | -1.11 | -0.96 | -1.80 | -0.42 | -1.11 |
| 2020 | 0.10 | 0.47 | -0.17 | 1.12 | 0.38 | 0.47 | -0.17 |
| 2021 | 0.05 | 0.09 | -0.50 | -0.40 | -1.03 | 0.09 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.48

- Top 1% of name-days: 68% of the gross P&L (23% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.93% against 0.90%).
- Against the market: long side 0.83% a year (Sharpe 0.53), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 91%. Raw: long 8.70%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.15% | 0.18 | 0.17 |
| mid | 10% | 0.09% | 0.08 | 0.31 |
| high | 73% | 0.66% | 0.49 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.085% | 9.5% | 2256 |
| XEC@2004-01-02 |  | 0.081% | 9.0% | 2475 |
| JWN@2004-01-02 | JWN | 0.076% | 8.4% | 2517 |
| MWK@2019-06-12 | ATER | 0.075% | 8.3% | 169 |
| FOLD@2007-05-31 | FOLD | 0.068% | 7.5% | 1319 |
| DK@2006-05-04 | DK | -0.066% | -7.4% | 2517 |
| GDOT@2010-07-22 | GDOT | -0.065% | -7.2% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.063% | 7.0% | 1740 |
| KORS@2011-12-15 | CPRI | 0.061% | 6.8% | 2218 |
| X@2004-01-02 | X | 0.061% | 6.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00636 | -53.5% | 0.3405% | 3.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00453 | 74.6% | 0.3381% | 3.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00288 | 112.4% | -0.3235% | -3.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00483 | -66.0% | 0.3184% | 3.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00287 | 108.3% | -0.3114% | -3.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00286 | 106.0% | 0.3030% | 3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00210 | 134.8% | -0.2831% | -3.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00269 | 103.9% | -0.2791% | -3.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00385 | 70.0% | 0.2697% | 3.0% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00472 | 54.5% | -0.2571% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 3% of the gross P&L (14% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.02% against 0.94%).
- Against the market: long side 0.92% a year (Sharpe 0.55), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 8.79%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.25% | 0.28 | 0.17 |
| mid | -10% | -0.09% | -0.07 | 0.31 |
| high | 83% | 0.78% | 0.55 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.111% | -11.8% | 996 |
| JWN@2004-01-02 | JWN | 0.077% | 8.2% | 1409 |
| SPWRA@2008-09-30 | SPWR | 0.076% | 8.1% | 1063 |
| X@2004-01-02 | X | 0.067% | 7.1% | 1639 |
| FOLD@2007-05-31 | FOLD | 0.067% | 7.1% | 364 |
| XEC@2004-01-02 |  | 0.067% | 7.1% | 1578 |
| AVII@2004-01-02 | SRPT | 0.065% | 6.9% | 1039 |
| GDOT@2010-07-22 | GDOT | -0.063% | -6.7% | 1226 |
| SLCA@2012-02-01 | SLCA | 0.062% | 6.6% | 953 |
| MWK@2019-06-12 | ATER | 0.061% | 6.5% | 65 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00409 | 134.8% | -0.5515% | -5.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00528 | 74.6% | 0.3941% | 4.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00355 | 108.3% | -0.3846% | -4.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00398 | 92.7% | -0.3690% | -3.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00511 | -66.0% | 0.3370% | 3.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00296 | 112.4% | -0.3324% | -3.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00550 | -59.5% | 0.3273% | 3.5% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00611 | -53.5% | 0.3271% | 3.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00336 | 95.2% | 0.3203% | 3.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00295 | 106.0% | 0.3127% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.00 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **93,767**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
