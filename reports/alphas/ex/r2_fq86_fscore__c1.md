# r2_fq86_fscore__c1

Control (one check alone): NI > 0 (1, else 0; missing no position).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.13 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.07 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 531% / 13% / 111% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 23% |
| event IC (scored names only), mean / t-stat | -0.0058 / -1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.81% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.24 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.24 |
| residual Sharpe after momentum and reversal | -0.13 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.09 |
| rank IC x 100 | 0.15 | 0.59 |
| IC t-stat | 1.15 | 3.86 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.68 |
| Sharpe, gross, best-net half-life | -0.24 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.20 | **-0.13** | -0.15 | 0.01 | 0.06 |
| unsmoothed (h0) | -0.20 | -0.13 | -0.15 | 0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.04 | -0.44 | 0.05 | 0.05 | -0.24 | -0.29 | 0.05 | -0.19 | 0.11 | 0.31 | 0.28 | 0.68 | 0.26 | -0.31 | 0.60 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.20 | -1.28% | 0.46% | 3.6% |
| 2 | -0.45 | -0.23 | -1.28% | 0.37% | 3.0% |
| 5 | -0.47 | -0.26 | -1.34% | 0.35% | 2.8% |
| 10 | -0.48 | -0.27 | -1.36% | 0.34% | 2.7% |
| 20 | -0.48 | -0.27 | -1.36% | 0.33% | 2.6% |
| 40 | -0.46 | -0.26 | -1.32% | 0.33% | 2.6% |
| 60 | -0.44 | -0.24 | -1.27% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.14 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.67 | -1.02 | -0.67 | -1.02 | -1.19 | -1.49 |
| 2013 | 0.07 | -0.93 | -1.29 | -0.93 | -1.29 | -0.73 | -1.01 |
| 2014 | -0.39 | -1.15 | -1.42 | -1.15 | -1.42 | -1.30 | -1.53 |
| 2015 | -0.04 | 0.73 | 0.48 | 0.73 | 0.48 | 0.53 | 0.33 |
| 2016 | 0.84 | 1.57 | 1.31 | 1.57 | 1.31 | 1.55 | 1.35 |
| 2017 | 0.43 | -1.22 | -1.52 | -1.22 | -1.52 | -1.40 | -1.64 |
| 2018 | -0.11 | -1.17 | -1.45 | -1.17 | -1.45 | -1.40 | -1.61 |
| 2019 | 0.27 | -0.01 | -0.27 | -0.01 | -0.27 | -0.20 | -0.41 |
| 2020 | -0.52 | -1.50 | -1.69 | -1.50 | -1.69 | -1.21 | -1.35 |
| 2021 | 1.17 | 2.03 | 1.82 | 2.03 | 1.82 | 2.28 | 2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.20

- Top 1% of name-days: 531% of the gross P&L (13% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.18% against -0.57%).
- Against the market: long side -0.07% a year (Sharpe -0.04), short side -0.54% (Sharpe -0.19; positive = its names lagged the market); long share 11%. Raw: long 7.81%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -94% | 0.53% | 0.37 | 0.37 |
| mid | 115% | -0.66% | -0.49 | 0.34 |
| high | 79% | -0.45% | -0.48 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.086% | 15.1% | 2478 |
| ALNY@2004-05-28 | ALNY | -0.079% | 13.8% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.069% | 12.0% | 2466 |
| DXCM@2005-04-14 | DXCM | -0.063% | 11.0% | 2480 |
| UCO@2004-01-02 | AROC | -0.062% | 10.9% | 2011 |
| PANW@2012-07-20 | PANW | -0.060% | 10.5% | 2081 |
| AVII@2004-01-02 | SRPT | -0.057% | 10.0% | 2328 |
| W@2014-10-02 | W | -0.052% | 9.1% | 1574 |
| CENX@2004-01-02 | CENX | -0.052% | 9.1% | 1931 |
| NBIX@2004-01-02 | NBIX | -0.052% | 9.1% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00114 | 281.1% | -0.3192% | 5.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00208 | 114.4% | -0.2384% | 4.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00113 | 199.7% | -0.2262% | 4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00132 | 168.1% | -0.2212% | 3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00151 | 146.0% | 0.2208% | -3.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00175 | 112.4% | -0.1972% | 3.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00193 | 97.6% | -0.1884% | 3.3% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00483 | 38.4% | -0.1857% | 3.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00248 | 71.5% | -0.1771% | 3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00115 | 151.2% | -0.1738% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | -0.02 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **83,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
