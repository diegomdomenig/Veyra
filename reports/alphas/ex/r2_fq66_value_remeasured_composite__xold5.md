# r2_fq66_value_remeasured_composite__xold5

Rank of the main score less its fit on the ranks of the five old yields separately (book, earnings, cash flow and sales to price, EBIT / EV; each within industry).

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 246% / 11% / -19% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.46 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.14 |
| residual Sharpe after momentum and reversal | 0.77 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.14 |
| rank IC x 100 | -0.14 | -0.03 |
| IC t-stat | -1.46 | -0.24 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.42 |
| Sharpe, gross, best-net half-life | 0.20 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.17 |
| best-net half-life | 5 | 5 |
| style R² | 0.52 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.77** | -0.25 | -0.07 | 0.37 |
| unsmoothed (h0) | 0.27 | 0.77 | -0.25 | -0.07 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | 0.01 | -0.24 | -0.02 | 0.06 | -0.16 | -0.56 | 0.22 | -0.43 | -0.04 | 0.35 | 0.19 | 0.19 | 0.11 | -0.40 | 0.52 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.27 | -0.64% | 0.91% | 7.2% |
| 2 | -0.13 | 0.24 | -0.24% | 0.44% | 3.5% |
| 5 | -0.11 | 0.20 | -0.21% | 0.35% | 2.8% |
| 10 | -0.13 | 0.17 | -0.24% | 0.31% | 2.5% |
| 20 | -0.15 | 0.14 | -0.28% | 0.29% | 2.3% |
| 40 | -0.17 | 0.11 | -0.32% | 0.27% | 2.1% |
| 60 | -0.18 | 0.10 | -0.33% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.14 | -0.15 | -0.15 | -0.15 | -0.15 | -0.16 | -0.16 | -0.17 | -0.17 | -0.16 | -0.17 | -0.17 | -0.18 | -0.17 | -0.18 | -0.17 | -0.18 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.64 | -1.52 | -0.64 | -1.52 | -0.65 | -1.11 |
| 2013 | -0.05 | 0.13 | -0.83 | 0.13 | -0.83 | 0.04 | -0.43 |
| 2014 | 0.07 | 0.75 | -0.25 | 0.75 | -0.25 | 0.48 | -0.01 |
| 2015 | -0.38 | 0.11 | -0.51 | 0.11 | -0.51 | -0.05 | -0.37 |
| 2016 | 0.43 | 2.04 | 1.41 | 2.04 | 1.41 | 1.85 | 1.52 |
| 2017 | -0.30 | -0.41 | -1.03 | -0.41 | -1.03 | -0.45 | -0.77 |
| 2018 | 0.19 | 1.36 | 0.66 | 1.36 | 0.66 | 1.26 | 0.90 |
| 2019 | -0.46 | 0.14 | -0.51 | 0.14 | -0.51 | 0.12 | -0.23 |
| 2020 | -0.73 | -0.62 | -1.01 | -0.62 | -1.01 | -0.68 | -0.89 |
| 2021 | -0.05 | 0.60 | 0.07 | 0.60 | 0.07 | 0.73 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: 246% of the gross P&L (11% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.44% against 0.52%).
- Against the market: long side 0.74% a year (Sharpe 0.63), short side -0.22% (Sharpe -0.17; positive = its names lagged the market); long share 142%. Raw: long 8.62%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 168% | 0.87% | 0.84 | 0.33 |
| mid | -83% | -0.43% | -0.42 | 0.32 |
| high | 15% | 0.08% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.054% | -10.4% | 1471 |
| BYD@2004-01-02 | BYD | -0.046% | -8.8% | 2471 |
| GES@2004-01-02 | GES | 0.044% | 8.6% | 2517 |
| LCC@2005-09-27 | AAL | -0.044% | -8.6% | 2516 |
| QDEL@2004-01-02 | QDEL | -0.044% | -8.5% | 2473 |
| SM@2004-01-02 | SM | 0.043% | 8.3% | 2307 |
| MED@2004-01-02 | MED | 0.042% | 8.1% | 2465 |
| EQT@2004-01-02 | EQT | -0.041% | -8.0% | 725 |
| GNRC@2010-02-11 | GNRC | -0.040% | -7.8% | 2469 |
| ASF@2004-01-02 | NSP | 0.039% | 7.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00129 | 146.0% | -0.1889% | -3.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00154 | 112.4% | -0.1726% | -3.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00195 | 87.7% | 0.1714% | 3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00140 | 114.4% | -0.1606% | -3.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00193 | 83.0% | 0.1599% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1547% | 3.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00123 | 124.5% | -0.1526% | -3.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00200 | 75.0% | 0.1496% | 2.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00151 | 84.4% | 0.1276% | 2.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00140 | 85.2% | 0.1191% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.20 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **78,486**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
