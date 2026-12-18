# r2_in5_buy_breadth__seas_small

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before; W = 30 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.04 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 17% / 1% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.78% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.80 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.83 | 0.72 |
| residual Sharpe after momentum and reversal | 1.04 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.97 |
| rank IC x 100 | -0.11 | -0.20 |
| IC t-stat | -1.00 | -1.89 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.19 |
| Sharpe, gross, best-net half-life | 0.88 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **1.04** | -0.14 | 0.03 | 0.13 |
| unsmoothed (h0) | 0.83 | 0.87 | -0.06 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | -0.03 | -0.03 | 0.03 | -0.06 | -0.31 | -0.08 | -0.06 | -0.13 | 0.14 | 0.12 | 0.09 | 0.00 | -0.13 | 0.14 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.83 | -0.33% | 1.68% | 13.3% |
| 2 | 0.01 | 0.76 | 0.02% | 1.17% | 9.3% |
| 5 | 0.07 | 0.70 | 0.14% | 0.93% | 7.4% |
| 10 | 0.13 | 0.67 | 0.25% | 0.74% | 5.9% |
| 20 | 0.25 | 0.71 | 0.45% | 0.58% | 4.6% |
| 40 | 0.42 | 0.82 | 0.75% | 0.47% | 3.7% |
| 60 | 0.51 | 0.88 | 0.91% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.12 | -0.13 | -0.08 | -0.10 | -0.11 | -0.11 | -0.09 | -0.10 | -0.09 | -0.11 | -0.11 | -0.14 | -0.12 | -0.15 | -0.17 | -0.18 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.18 | -0.62 | 0.18 | -1.04 | -0.18 | -0.62 |
| 2013 | 0.08 | 0.12 | -0.30 | 1.11 | 0.02 | 0.12 | -0.30 |
| 2014 | -0.57 | -0.41 | -0.89 | -0.37 | -1.60 | -0.41 | -0.89 |
| 2015 | -0.23 | 0.27 | -0.14 | -0.69 | -1.70 | 0.27 | -0.14 |
| 2016 | 0.32 | 2.54 | 2.14 | 3.25 | 2.30 | 2.54 | 2.14 |
| 2017 | -0.48 | -0.45 | -0.85 | 0.04 | -0.93 | -0.45 | -0.85 |
| 2018 | 0.09 | 2.51 | 2.10 | 1.21 | 0.18 | 2.51 | 2.10 |
| 2019 | 0.13 | 2.49 | 2.15 | 2.19 | 1.23 | 2.49 | 2.15 |
| 2020 | -0.18 | 1.14 | 0.86 | 0.58 | -0.24 | 1.14 | 0.86 |
| 2021 | 0.04 | -0.03 | -0.43 | 0.44 | -0.57 | -0.03 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 36% of the gross P&L (17% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.78% against 1.58%).
- Against the market: long side 0.77% a year (Sharpe 0.34), short side 0.78% (Sharpe 0.37; positive = its names lagged the market); long share 50%. Raw: long 8.65%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 1.43% | 0.96 | 0.66 |
| mid | 10% | 0.15% | 0.15 | 0.33 |
| high | 0% | 0.00% | 0.02 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.108% | 6.8% | 694 |
| ARQL@2004-01-02 |  | -0.072% | -4.6% | 168 |
| FLGT@2016-09-29 | FLGT | -0.068% | -4.3% | 441 |
| ANGI@2011-11-17 | ANGI | -0.062% | -3.9% | 2032 |
| ESPR@2013-06-26 | ESPR | 0.059% | 3.7% | 1761 |
| KRYS@2017-09-20 | KRYS | -0.059% | -3.7% | 587 |
| AEGR@2010-10-22 | AEGR | 0.059% | 3.7% | 816 |
| CVM@2004-01-02 | CVM | 0.058% | 3.7% | 587 |
| NNBR@2004-02-06 | NNBR | 0.055% | 3.5% | 1152 |
| REXX@2007-07-25 | REXX | -0.055% | -3.5% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00599 | -81.2% | 0.4861% | 3.1% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00229 | 168.1% | -0.3848% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00218 | 171.6% | -0.3741% | -2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00331 | 103.9% | -0.3441% | -2.2% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00514 | 61.5% | -0.3161% | -2.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00357 | -87.3% | 0.3117% | 2.0% | yes |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00490 | 60.2% | -0.2950% | -1.9% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00378 | 75.0% | 0.2834% | 1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00228 | 121.7% | -0.2773% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00098 | 281.1% | 0.2748% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 24% of the gross P&L (17% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.56% against 1.59%).
- Against the market: long side 0.67% a year (Sharpe 0.25), short side 0.91% (Sharpe 0.33; positive = its names lagged the market); long share 43%. Raw: long 8.55%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | 1.79% | 1.11 | 0.68 |
| mid | -12% | -0.20% | -0.17 | 0.32 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.173% | 10.9% | 1301 |
| EPZM@2013-05-31 | EPZM | -0.120% | -7.5% | 1783 |
| ASPS@2009-08-10 | ASPS | 0.107% | 6.7% | 1886 |
| LE@2014-04-07 | LE | 0.104% | 6.5% | 1700 |
| ITCI@2014-01-31 | ITCI | -0.098% | -6.1% | 1395 |
| INSM@2004-01-02 | INSM | -0.092% | -5.8% | 1992 |
| CWEI@2004-01-02 | CWEI | 0.089% | 5.6% | 1187 |
| AXSM@2015-11-19 | AXSM | 0.086% | 5.4% | 467 |
| ANGI@2011-11-17 | ANGI | -0.078% | -4.9% | 1742 |
| TEX@2004-01-02 | TEX | -0.078% | -4.9% | 607 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00383 | 168.1% | -0.6434% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00207 | 193.5% | -0.4002% | -2.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00490 | -81.2% | 0.3979% | 2.5% | yes |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00622 | 61.5% | -0.3820% | -2.4% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00646 | -55.6% | 0.3588% | 2.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00411 | -87.3% | 0.3587% | 2.3% | yes |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00563 | -60.9% | 0.3429% | 2.2% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00668 | -48.9% | 0.3266% | 2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00267 | 121.7% | -0.3250% | -2.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00414 | 72.5% | -0.3006% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.10 | 2.19 |

## Trials

Trials in this window, every evaluation counted: **32,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
