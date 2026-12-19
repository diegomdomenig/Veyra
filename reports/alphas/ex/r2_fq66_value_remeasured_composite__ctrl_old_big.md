# r2_fq66_value_remeasured_composite__ctrl_old_big

Control: the rebuilt old composite (__ctrl_old) in the 1,000 largest names only.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.19 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / 34% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.77 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0041 / -1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -2.16% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.61% / -0.90% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | -0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.34 | -0.23 |
| residual Sharpe after momentum and reversal | -0.19 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.20 |
| rank IC x 100 | -0.24 | -0.15 |
| IC t-stat | -1.77 | -1.02 |
| P&L t-stat, gross, unsmoothed | -1.02 | -0.73 |
| Sharpe, gross, best-net half-life | -0.36 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.37 |
| best-net half-life | 2 | 2 |
| style R² | 0.76 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.34 | **-0.19** | -0.61 | 0.08 | 0.45 |
| unsmoothed (h0) | -0.34 | -0.19 | -0.61 | 0.08 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.12 | -0.38 | -0.03 | 0.07 | -0.07 | -0.64 | -0.04 | -0.52 | 0.02 | 0.45 | 0.47 | 0.55 | 0.46 | -0.38 | 0.76 | -1.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.34 | -2.40% | 0.75% | 6.0% |
| 2 | -0.52 | -0.36 | -2.16% | 0.40% | 3.2% |
| 5 | -0.53 | -0.39 | -2.18% | 0.32% | 2.5% |
| 10 | -0.54 | -0.41 | -2.22% | 0.28% | 2.2% |
| 20 | -0.55 | -0.42 | -2.23% | 0.26% | 2.1% |
| 40 | -0.55 | -0.42 | -2.19% | 0.25% | 2.0% |
| 60 | -0.54 | -0.42 | -2.13% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.26 | -0.26 | -0.26 | -0.27 | -0.26 | -0.27 | -0.27 | -0.28 | -0.28 | -0.27 | -0.28 | -0.28 | -0.30 | -0.29 | -0.29 | -0.29 | -0.28 | -0.30 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.20 | -0.19 | 0.20 | -0.19 | 0.25 | -0.00 |
| 2013 | 0.36 | 0.65 | 0.22 | 0.65 | 0.22 | 0.62 | 0.34 |
| 2014 | 0.25 | -0.14 | -0.53 | -0.14 | -0.53 | -0.16 | -0.41 |
| 2015 | -0.65 | -0.97 | -1.25 | -0.97 | -1.25 | -0.97 | -1.15 |
| 2016 | 0.64 | 2.13 | 1.83 | 2.13 | 1.83 | 2.15 | 1.96 |
| 2017 | -0.28 | -1.17 | -1.54 | -1.17 | -1.54 | -1.32 | -1.55 |
| 2018 | -1.18 | -2.41 | -2.69 | -2.41 | -2.69 | -2.51 | -2.68 |
| 2019 | -0.51 | -0.15 | -0.37 | -0.15 | -0.37 | -0.04 | -0.19 |
| 2020 | -1.25 | -1.74 | -1.89 | -1.74 | -1.89 | -1.85 | -1.95 |
| 2021 | 0.24 | 1.04 | 0.86 | 1.04 | 0.86 | 1.01 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.34

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -1.30% against -1.40%).
- Against the market: long side -0.60% a year (Sharpe -0.27), short side -0.80% (Sharpe -0.23; positive = its names lagged the market); long share 43%. Raw: long 7.29%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.02% | -0.08 | 0.03 |
| mid | 33% | -0.47% | -0.27 | 0.34 |
| high | 65% | -0.91% | -0.33 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.104% | 7.4% | 2478 |
| NFLX@2004-01-02 | NFLX | -0.096% | 6.9% | 2507 |
| DXCM@2005-04-14 | DXCM | -0.081% | 5.8% | 1984 |
| URI@2004-01-02 | URI | 0.078% | -5.6% | 2491 |
| UAG@2004-01-02 | PAG | 0.073% | -5.2% | 2511 |
| FTNT@2009-11-18 | FTNT | -0.070% | 5.0% | 2456 |
| POOL@2004-01-02 | POOL | -0.069% | 4.9% | 2304 |
| TDG@2006-03-15 | TDG | -0.069% | 4.9% | 2517 |
| W@2014-10-02 | W | -0.068% | 4.9% | 1574 |
| PANW@2012-07-20 | PANW | -0.067% | 4.8% | 2081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00326 | 99.8% | -0.3252% | 2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00248 | 98.0% | -0.2433% | 1.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00205 | 112.2% | -0.2302% | 1.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00273 | 71.9% | 0.1963% | -1.4% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00280 | -69.6% | 0.1950% | -1.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00263 | -72.0% | 0.1897% | -1.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00225 | 81.6% | -0.1838% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00191 | -89.9% | 0.1712% | -1.2% | yes |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00242 | 70.0% | -0.1697% | 1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00225 | 69.2% | -0.1559% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.27 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **78,227**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
