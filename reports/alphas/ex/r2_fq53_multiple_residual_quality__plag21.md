# r2_fq53_multiple_residual_quality__plag21

Doubt test: the main score with the price input lagged 21 more sessions (EV at the close 22 sessions back, in the fits and the daily residual).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.09 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -208% / 12% / 241% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -1.88 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.04 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | 0.04 |
| residual Sharpe after momentum and reversal | 0.28 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | 0.00 |
| rank IC x 100 | -0.30 | -0.48 |
| IC t-stat | -1.88 | -2.45 |
| P&L t-stat, gross, unsmoothed | -0.19 | 0.13 |
| Sharpe, gross, best-net half-life | -0.06 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **0.28** | -0.43 | -0.03 | 0.42 |
| unsmoothed (h0) | -0.06 | 0.33 | -0.46 | -0.05 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.36 | -0.05 | 0.07 | -0.10 | -0.62 | 0.03 | -0.53 | 0.01 | 0.40 | 0.43 | 0.50 | 0.45 | -0.36 | 0.69 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.06 | -0.98% | 0.54% | 4.3% |
| 2 | -0.27 | -0.07 | -0.84% | 0.36% | 2.9% |
| 5 | -0.26 | -0.08 | -0.80% | 0.32% | 2.5% |
| 10 | -0.25 | -0.07 | -0.76% | 0.29% | 2.3% |
| 20 | -0.24 | -0.07 | -0.73% | 0.28% | 2.2% |
| 40 | -0.23 | -0.06 | -0.72% | 0.27% | 2.1% |
| 60 | -0.23 | -0.06 | -0.69% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.30 | -0.31 | -0.32 | -0.33 | -0.33 | -0.33 | -0.34 | -0.34 | -0.33 | -0.34 | -0.34 | -0.34 | -0.34 | -0.35 | -0.35 | -0.35 | -0.35 | -0.35 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.17 | -0.44 | 0.15 | -0.25 | -0.17 | -0.44 |
| 2013 | 0.51 | 1.49 | 1.19 | 1.63 | 1.17 | 1.49 | 1.19 |
| 2014 | 0.61 | 2.00 | 1.74 | 1.83 | 1.43 | 2.00 | 1.74 |
| 2015 | -0.47 | -0.09 | -0.34 | -0.13 | -0.48 | -0.09 | -0.34 |
| 2016 | 0.53 | 1.79 | 1.59 | 1.67 | 1.34 | 1.79 | 1.59 |
| 2017 | -0.59 | -1.22 | -1.44 | -1.01 | -1.33 | -1.22 | -1.44 |
| 2018 | -0.98 | -1.52 | -1.70 | -1.41 | -1.67 | -1.52 | -1.70 |
| 2019 | -0.95 | -0.48 | -0.63 | -0.48 | -0.70 | -0.48 | -0.63 |
| 2020 | -1.58 | -1.76 | -1.88 | -1.89 | -2.08 | -1.76 | -1.88 |
| 2021 | 0.22 | 1.34 | 1.23 | 1.15 | 0.98 | 1.34 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: -208% of the gross P&L (12% of the absolute contributions); top 10 names: 241%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.26% against -0.17%).
- Against the market: long side 0.31% a year (Sharpe 0.22), short side -0.48% (Sharpe -0.21; positive = its names lagged the market); long share -190%. Raw: long 8.18%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -143% | 0.25% | 0.25 | 0.32 |
| mid | 168% | -0.29% | -0.19 | 0.34 |
| high | 75% | -0.13% | -0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.086% | 49.9% | 565 |
| GME@2004-01-02 | GME | 0.076% | -44.3% | 2285 |
| EXAS@2004-01-02 | EXAS | -0.055% | 32.1% | 2469 |
| TWP@2004-01-02 | TREX | -0.055% | 31.9% | 2471 |
| MPWR@2004-11-19 | MPWR | -0.055% | 31.9% | 2468 |
| TSLA@2010-06-29 | TSLA | -0.051% | 29.5% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.051% | 29.4% | 2480 |
| RGEN@2004-01-02 | RGEN | -0.049% | 28.3% | 1911 |
| AAON@2004-01-02 | AAON | -0.045% | 26.2% | 2466 |
| ENPH@2012-03-30 | ENPH | -0.045% | 26.0% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00212 | 151.2% | -0.3206% | 18.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00174 | 172.2% | -0.3004% | 17.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00151 | 134.8% | 0.2042% | -11.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00115 | 170.8% | 0.1963% | -11.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00104 | 168.1% | 0.1743% | -10.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00144 | 120.1% | -0.1735% | 10.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00164 | 103.9% | 0.1700% | -9.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00207 | 76.3% | -0.1579% | 9.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00180 | 86.9% | -0.1567% | 9.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00150 | 99.8% | -0.1495% | 8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: 220%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.25% against -0.19%).
- Against the market: long side 0.36% a year (Sharpe 0.25), short side -0.55% (Sharpe -0.24; positive = its names lagged the market); long share -191%. Raw: long 8.22%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -109% | 0.21% | 0.22 | 0.32 |
| mid | 86% | -0.17% | -0.11 | 0.34 |
| high | 123% | -0.24% | -0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.081% | 41.7% | 565 |
| TWP@2004-01-02 | TREX | -0.053% | 27.0% | 2471 |
| MPWR@2004-11-19 | MPWR | -0.053% | 27.0% | 2468 |
| EXAS@2004-01-02 | EXAS | -0.052% | 26.8% | 2468 |
| TSLA@2010-06-29 | TSLA | -0.051% | 26.1% | 2478 |
| ENPH@2012-03-30 | ENPH | -0.050% | 25.6% | 989 |
| RGEN@2004-01-02 | RGEN | -0.048% | 24.6% | 1911 |
| GME@2004-01-02 | GME | 0.048% | -24.6% | 2262 |
| DXCM@2005-04-14 | DXCM | -0.046% | 23.8% | 2479 |
| UBNT@2011-10-14 | UI | -0.043% | 21.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00177 | 172.2% | -0.3040% | 15.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00196 | 151.2% | -0.2959% | 15.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 230.9% | 0.2138% | -11.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00140 | 120.1% | -0.1687% | 8.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00219 | 76.3% | -0.1675% | 8.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1665% | -8.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1637% | -8.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00117 | 134.8% | 0.1579% | -8.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00177 | 87.0% | -0.1540% | 7.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00175 | 86.9% | -0.1518% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.29 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **67,265**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
