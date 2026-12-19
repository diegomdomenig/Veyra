# r2_an57_bk_skill_rc__ls_up

As ls on upgrades only: long the good brokers' upgrades, short the poor brokers' upgrades.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 9.9% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.53 |
| residual Sharpe after momentum and reversal | 0.55 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.53 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 1.51 | 1.06 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.70 |
| Sharpe, gross, best-net half-life | 0.51 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.13 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.55** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.55 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.05 | -0.03 | 0.00 | -0.03 | 0.05 | 0.02 | 0.04 | 0.04 | -0.06 | -0.07 | -0.06 | -0.04 | -0.00 | 0.01 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.54 | -0.78% | 1.78% | 14.1% |
| 2 | -0.16 | 0.51 | -0.35% | 1.24% | 9.9% |
| 5 | -0.21 | 0.37 | -0.45% | 0.99% | 7.9% |
| 10 | -0.37 | 0.15 | -0.74% | 0.79% | 6.3% |
| 20 | -0.55 | -0.08 | -0.99% | 0.60% | 4.8% |
| 40 | -0.72 | -0.27 | -1.14% | 0.46% | 3.6% |
| 60 | -0.74 | -0.31 | -1.11% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.05 | 0.03 | 0.03 | 0.02 | 0.00 | 0.01 | 0.00 | -0.01 | 0.00 | 0.00 | -0.03 | -0.03 | -0.04 | -0.04 | -0.02 | -0.05 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.28 | -1.06 | -0.28 | -1.06 | -0.32 | -0.93 |
| 2013 | -0.05 | 0.41 | -0.51 | 0.41 | -0.51 | 0.12 | -0.60 |
| 2014 | -0.11 | 0.62 | -0.34 | 0.62 | -0.34 | 0.90 | 0.15 |
| 2015 | 0.09 | 1.48 | 0.56 | 1.48 | 0.56 | 1.27 | 0.58 |
| 2016 | 0.15 | 0.24 | -0.65 | 0.24 | -0.65 | 0.03 | -0.65 |
| 2017 | 0.09 | 0.89 | -0.07 | 0.89 | -0.07 | 1.27 | 0.53 |
| 2018 | 0.13 | 0.46 | -0.48 | 0.46 | -0.48 | 0.84 | 0.12 |
| 2019 | 0.04 | 0.43 | -0.34 | 0.43 | -0.34 | 0.28 | -0.30 |
| 2020 | 0.29 | 2.30 | 1.45 | 2.30 | 1.45 | 1.87 | 1.23 |
| 2021 | -0.03 | -0.99 | -1.82 | -0.99 | -1.82 | -0.87 | -1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 25% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.21% against 1.25%).
- Against the market: long side 1.04% a year (Sharpe 0.49), short side 0.21% (Sharpe 0.10; positive = its names lagged the market); long share 83%. Raw: long 8.92%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.23% | -0.18 | 0.15 |
| mid | -2% | -0.03% | -0.02 | 0.30 |
| high | 121% | 1.51% | 0.86 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.111% | 8.9% | 620 |
| LEAP@2005-06-29 | LEAP | -0.109% | -8.7% | 253 |
| XEC@2004-01-02 |  | 0.101% | 8.1% | 1065 |
| CWEI@2004-01-02 | CWEI | -0.100% | -8.0% | 216 |
| ATHN@2007-09-20 | ATHN | -0.097% | -7.8% | 677 |
| BOLD@2016-07-20 |  | 0.095% | 7.7% | 163 |
| WDC@2004-01-02 | WDC | -0.092% | -7.3% | 1326 |
| F@2004-01-02 | F | -0.089% | -7.1% | 1000 |
| ACIA@2016-05-13 |  | 0.086% | 6.9% | 250 |
| JWN@2004-01-02 | JWN | 0.085% | 6.9% | 718 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00823 | 112.4% | -0.9254% | -7.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00597 | 106.0% | 0.6324% | 5.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01031 | -59.5% | 0.6136% | 4.9% |  |
| 2019-07-09 | ACIA@2016-05-13 | ACIA | 0.01487 | 35.1% | 0.5213% | 4.2% |  |
| 2016-08-10 | SPWRA@2008-09-30 | SPWR | -0.01555 | -30.2% | 0.4704% | 3.8% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00653 | 70.0% | 0.4572% | 3.7% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00741 | 60.2% | 0.4460% | 3.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00680 | 62.4% | 0.4244% | 3.4% |  |
| 2016-06-06 | MRTX@2013-07-15 | MRTX | 0.00905 | -44.4% | -0.4018% | -3.2% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00900 | -42.7% | 0.3848% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.02 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **93,809**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
