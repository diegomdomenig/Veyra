# r2_fq66_value_remeasured_composite__ctrl_oey

Control (FQ66 component, FQ49a): within-industry rank of owner earnings / EV; ex-financials.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -252% / 12% / -40% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.16 |
| residual Sharpe after momentum and reversal | 0.34 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.26 |
| rank IC x 100 | 0.36 | 0.57 |
| IC t-stat | 2.32 | 3.06 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.49 |
| Sharpe, gross, best-net half-life | 0.15 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.73 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.34** | -0.37 | 0.05 | 0.26 |
| unsmoothed (h0) | 0.15 | 0.34 | -0.37 | 0.05 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | -0.42 | -0.02 | 0.07 | -0.15 | -0.48 | -0.06 | -0.47 | 0.11 | 0.42 | 0.43 | 0.67 | 0.43 | -0.37 | 0.73 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.15 | -0.35% | 0.58% | 4.6% |
| 2 | -0.16 | 0.03 | -0.52% | 0.39% | 3.1% |
| 5 | -0.21 | -0.03 | -0.69% | 0.34% | 2.7% |
| 10 | -0.25 | -0.08 | -0.82% | 0.31% | 2.5% |
| 20 | -0.28 | -0.12 | -0.93% | 0.30% | 2.3% |
| 40 | -0.32 | -0.16 | -1.05% | 0.29% | 2.3% |
| 60 | -0.32 | -0.16 | -1.06% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.31 | 0.28 | 0.26 | 0.25 | 0.24 | 0.23 | 0.22 | 0.21 | 0.20 | 0.21 | 0.20 | 0.19 | 0.19 | 0.19 | 0.18 | 0.16 | 0.16 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 0.83 | 0.28 | 0.83 | 0.28 | 0.83 | 0.28 |
| 2013 | 1.03 | 1.84 | 1.33 | 1.84 | 1.33 | 1.84 | 1.33 |
| 2014 | 0.98 | 0.42 | 0.01 | 0.42 | 0.01 | 0.42 | 0.01 |
| 2015 | 0.22 | -0.16 | -0.44 | -0.16 | -0.44 | -0.16 | -0.44 |
| 2016 | 1.30 | 2.58 | 2.29 | 2.58 | 2.29 | 2.58 | 2.29 |
| 2017 | 0.09 | -1.41 | -1.73 | -1.41 | -1.73 | -1.41 | -1.73 |
| 2018 | -0.17 | -0.80 | -1.09 | -0.80 | -1.09 | -0.80 | -1.09 |
| 2019 | -0.53 | -0.72 | -0.97 | -0.72 | -0.97 | -0.72 | -0.97 |
| 2020 | -1.24 | -1.47 | -1.63 | -1.47 | -1.63 | -1.47 | -1.63 |
| 2021 | 1.42 | 2.12 | 1.93 | 2.12 | 1.93 | 2.12 | 1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: -252% of the gross P&L (12% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.70% against 0.48%).
- Against the market: long side 0.48% a year (Sharpe 0.25), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 8.36%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | 0.63% | 0.43 | 0.35 |
| mid | -35% | -0.17% | -0.12 | 0.33 |
| high | 4% | 0.02% | 0.02 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.061% | -12.7% | 2327 |
| TSLA@2010-06-29 | TSLA | -0.051% | -10.6% | 2478 |
| ITCI@2014-01-31 | ITCI | -0.048% | -10.0% | 1595 |
| HEES@2006-01-31 | HEES | 0.047% | 9.7% | 2412 |
| CD@2004-01-02 | CAR | 0.045% | 9.4% | 2517 |
| WST@2004-01-02 | WST | -0.042% | -8.8% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.040% | -8.3% | 2517 |
| W@2014-10-02 | W | -0.039% | -8.2% | 1574 |
| AMD@2004-01-02 | AMD | -0.039% | -8.1% | 1532 |
| MOV@2004-01-02 | MOV | 0.038% | 8.0% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00131 | 230.9% | -0.3035% | -6.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00137 | 171.6% | -0.2356% | -4.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2191% | -4.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00108 | 168.1% | -0.1815% | -3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1662% | -3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1654% | -3.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00129 | 124.5% | -0.1611% | -3.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00182 | 87.7% | 0.1597% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00090 | 170.8% | -0.1533% | -3.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00164 | 91.1% | 0.1492% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.21 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **76,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
