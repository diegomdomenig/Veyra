# r2_ow38_cost_basis_overhang__xltn

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; as __xlt, also resid on the share bought in the last 4 quarters.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.19 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.28 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 17% / 19% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.88 |
| Sharpe, net, traded one session later | 0.90 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 1.49% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 1.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 0.88 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.07 | 0.82 |
| residual Sharpe after momentum and reversal | 1.19 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 0.94 |
| rank IC x 100 | 0.09 | 0.23 |
| IC t-stat | 1.34 | 2.81 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.29 |
| Sharpe, gross, best-net half-life | 1.23 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.88 | 0.62 |
| best-net half-life | 20 | 20 |
| style R² | 0.17 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.23 | **1.19** | 0.09 | -0.01 | 0.05 |
| unsmoothed (h0) | 1.07 | 0.89 | 0.08 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | -0.13 | 0.12 | -0.07 | -0.18 | 0.19 | 0.01 | 0.07 | 0.16 | -0.26 | -0.15 | -0.02 | -0.05 | 0.01 | 0.17 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 1.07 | 0.43% | 1.26% | 10.0% |
| 2 | 0.63 | 1.12 | 1.11% | 0.63% | 5.0% |
| 5 | 0.74 | 1.15 | 1.29% | 0.47% | 3.7% |
| 10 | 0.83 | 1.20 | 1.42% | 0.40% | 3.2% |
| 20 | 0.88 | 1.23 | 1.49% | 0.35% | 2.8% |
| 40 | 0.87 | 1.22 | 1.46% | 0.32% | 2.5% |
| 60 | 0.85 | 1.19 | 1.41% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.12 | 0.13 | 0.13 | 0.15 | 0.15 | 0.16 | 0.15 | 0.16 | 0.17 | 0.17 | 0.15 | 0.16 | 0.17 | 0.18 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.43 | 0.03 | 0.23 | -0.75 | 0.43 | 0.03 |
| 2013 | 0.05 | 0.88 | 0.45 | 0.50 | -0.55 | 0.88 | 0.45 |
| 2014 | 0.35 | 2.66 | 2.28 | 2.74 | 1.70 | 2.66 | 2.28 |
| 2015 | -0.06 | 0.26 | -0.12 | -0.39 | -1.37 | 0.26 | -0.12 |
| 2016 | -0.08 | 2.37 | 2.03 | 2.57 | 1.69 | 2.37 | 2.03 |
| 2017 | -0.29 | 0.44 | 0.06 | -0.40 | -1.33 | 0.44 | 0.06 |
| 2018 | -0.00 | 0.20 | -0.18 | -0.12 | -1.02 | 0.20 | -0.18 |
| 2019 | 0.11 | 0.94 | 0.59 | 1.02 | 0.05 | 0.94 | 0.59 |
| 2020 | 0.45 | 1.66 | 1.33 | 2.47 | 1.84 | 1.66 | 1.33 |
| 2021 | 0.40 | 1.96 | 1.69 | 1.10 | 0.55 | 1.96 | 1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.23

- Top 1% of name-days: 20% of the gross P&L (17% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.08% against 2.09%).
- Against the market: long side 0.83% a year (Sharpe 0.56), short side 1.28% (Sharpe 0.65; positive = its names lagged the market); long share 40%. Raw: long 8.69%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.69% | 0.61 | 0.36 |
| mid | 38% | 0.80% | 0.75 | 0.33 |
| high | 29% | 0.61% | 0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.077% | 3.7% | 1948 |
| GME@2004-01-02 | GME | 0.075% | 3.6% | 2285 |
| SM@2004-01-02 | SM | 0.068% | 3.3% | 2307 |
| OLG@2004-01-02 | BRS | 0.060% | 2.9% | 1742 |
| BLUE@2013-06-19 | BLUE | -0.060% | -2.9% | 1394 |
| ENPH@2012-03-30 | ENPH | -0.059% | -2.8% | 862 |
| CWEI@2004-01-02 |  | 0.058% | 2.8% | 1340 |
| KERX@2004-01-02 | KERX | 0.057% | 2.7% | 991 |
| SVU@2004-01-02 |  | 0.057% | 2.7% | 1220 |
| SIG@2004-11-16 | SIG | 0.054% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00244 | 199.7% | 0.4864% | 2.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00274 | 108.0% | 0.2965% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00163 | 168.1% | -0.2743% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00134 | 193.5% | -0.2585% | -1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00235 | 96.0% | -0.2257% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00148 | 146.0% | 0.2166% | 1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00237 | 87.7% | 0.2080% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00150 | 130.0% | 0.1950% | 0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00201 | 95.9% | 0.1926% | 0.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00242 | 72.5% | -0.1752% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 27% of the gross P&L (18% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.87% against 1.95%).
- Against the market: long side 1.06% a year (Sharpe 0.59), short side 0.90% (Sharpe 0.42; positive = its names lagged the market); long share 54%. Raw: long 8.94%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.75% | 0.63 | 0.36 |
| mid | 38% | 0.74% | 0.61 | 0.33 |
| high | 23% | 0.45% | 0.44 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.096% | 4.9% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.067% | 3.4% | 1948 |
| SVU@2004-01-02 |  | 0.066% | 3.4% | 1213 |
| ENPH@2012-03-30 | ENPH | -0.060% | -3.1% | 862 |
| BLUE@2013-06-19 | BLUE | -0.057% | -2.9% | 1394 |
| SM@2004-01-02 | SM | 0.057% | 2.9% | 2307 |
| WATT@2014-03-28 | WATT | -0.057% | -2.9% | 547 |
| WLT@2004-01-02 | WLT | -0.055% | -2.8% | 670 |
| MDP@2004-01-02 |  | 0.055% | 2.8% | 2498 |
| OLG@2004-01-02 | BRS | 0.053% | 2.7% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00231 | 199.7% | 0.4616% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00181 | 168.1% | -0.3050% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00206 | 146.0% | 0.3015% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00223 | 130.0% | 0.2900% | 1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00246 | 108.0% | 0.2659% | 1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00272 | 96.0% | -0.2606% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00191 | 112.2% | 0.2146% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00147 | 145.0% | -0.2124% | -1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00156 | 130.4% | -0.2041% | -1.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00266 | 73.9% | 0.1963% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.02 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **36,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
