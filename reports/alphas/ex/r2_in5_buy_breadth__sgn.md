# r2_in5_buy_breadth__sgn

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; signed ln(NB / 1.5) where NB >= 1, else 0: a single buyer counts against, two or more for; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.56** |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.58 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.49 / -0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 32% / 41% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0059 / -3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.63 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.41 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / -0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.56 | -0.39 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.56 | -0.46 |
| residual Sharpe after momentum and reversal | -0.58 | -0.53 |
| Sharpe, gross, returns clipped at ±30% | -0.49 | -0.34 |
| rank IC x 100 | 0.30 | 0.02 |
| IC t-stat | 2.02 | 0.20 |
| P&L t-stat, gross, unsmoothed | -2.01 | -1.65 |
| Sharpe, gross, best-net half-life | -0.59 | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.56 | **-0.58** | -0.06 | 0.04 | 0.02 |
| unsmoothed (h0) | -0.56 | -0.58 | -0.06 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.15 | -0.04 | -0.04 | 0.01 | 0.07 | -0.27 | -0.07 | -0.22 | -0.02 | 0.15 | 0.25 | 0.21 | 0.24 | -0.07 | 0.16 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | -0.56 | -3.38% | 1.97% | 15.7% |
| 2 | -1.43 | -0.65 | -2.90% | 1.34% | 10.6% |
| 5 | -1.28 | -0.63 | -2.53% | 1.03% | 8.2% |
| 10 | -1.16 | -0.61 | -2.20% | 0.80% | 6.3% |
| 20 | -1.07 | -0.60 | -1.96% | 0.60% | 4.8% |
| 40 | -1.01 | -0.61 | -1.82% | 0.46% | 3.7% |
| 60 | -0.96 | -0.59 | -1.72% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.24 | 0.15 | 0.17 | 0.25 | 0.25 | 0.27 | 0.33 | 0.41 | 0.39 | 0.35 | 0.35 | 0.38 | 0.41 | 0.43 | 0.48 | 0.33 | 0.34 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | -0.44 | -1.48 | -0.44 | -1.48 | -0.16 | -0.48 |
| 2013 | 0.09 | -1.27 | -2.55 | -1.27 | -2.55 | -0.71 | -1.15 |
| 2014 | 0.48 | -0.32 | -1.58 | -0.32 | -1.58 | -0.63 | -1.10 |
| 2015 | 0.23 | -1.72 | -2.76 | -1.72 | -2.76 | -2.62 | -2.97 |
| 2016 | -0.43 | 0.23 | -0.70 | 0.23 | -0.70 | 0.42 | 0.04 |
| 2017 | 0.34 | -0.23 | -1.39 | -0.23 | -1.39 | -0.95 | -1.35 |
| 2018 | 0.40 | -1.41 | -2.62 | -1.41 | -2.62 | -0.77 | -1.22 |
| 2019 | 0.45 | -0.29 | -1.48 | -0.29 | -1.48 | 0.00 | -0.34 |
| 2020 | 0.47 | 0.07 | -0.87 | 0.07 | -0.87 | -0.12 | -0.41 |
| 2021 | 0.57 | -0.64 | -1.58 | -0.64 | -1.58 | -0.70 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.56

- Top 1% of name-days: 97% of the gross P&L (32% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -0.97% against -1.16%).
- Against the market: long side -0.72% a year (Sharpe -0.30), short side -0.45% (Sharpe -0.20; positive = its names lagged the market); long share 61%. Raw: long 7.16%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | -0.16% | -0.12 | 0.34 |
| mid | 59% | -0.69% | -0.45 | 0.32 |
| high | 27% | -0.31% | -0.28 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.106% | 9.2% | 2517 |
| AAVL@2014-07-31 | ADVM | -0.093% | 8.0% | 650 |
| ASPS@2009-08-10 | ASPS | 0.092% | -7.9% | 2223 |
| NVAX@2004-01-02 | NVAX | -0.085% | 7.3% | 985 |
| LXK@2004-01-02 |  | -0.078% | 6.7% | 1238 |
| ZOLT@2004-01-02 |  | -0.075% | 6.4% | 543 |
| ARVN@2018-09-27 | ARVN | -0.072% | 6.2% | 525 |
| PRSP@2004-01-02 | PB | 0.065% | -5.6% | 2517 |
| SPN@2004-01-02 | SPN | -0.065% | 5.6% | 1761 |
| ZONA@2004-01-02 | RPRX | -0.063% | 5.4% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00610 | 199.7% | -1.2185% | 10.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01453 | -62.3% | -0.9052% | 7.8% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.01847 | -25.9% | -0.4780% | 4.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00489 | 95.1% | -0.4645% | 4.0% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.01252 | -27.7% | -0.3471% | 3.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00828 | 38.4% | -0.3181% | 2.7% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.00903 | -34.4% | -0.3108% | 2.7% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00692 | -44.1% | -0.3050% | 2.6% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.00848 | 35.5% | 0.3011% | -2.6% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | -0.01384 | 21.7% | -0.3008% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.14 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **31,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
