# r2_in5_buy_breadth__in

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB / sqrt(ROSTER + 1) where NB >= 2, ranked among names with at least one live buyer only (does breadth order buyers?); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.49 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.43 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 13% / 47% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -2.03 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 58% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.74 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.20 |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.81 |
| annual return, net of 5 bps | -2.93% |
| daily turnover | 7.2% |
| cost-model cost a year | 3.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.88% / -0.90% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.51 | -0.35 |
| residual Sharpe after momentum and reversal | -0.49 | -0.43 |
| Sharpe, gross, returns clipped at ±30% | -0.43 | -0.29 |
| rank IC x 100 | -0.09 | -0.09 |
| IC t-stat | -2.03 | -1.79 |
| P&L t-stat, gross, unsmoothed | -1.74 | -1.21 |
| Sharpe, gross, best-net half-life | -0.59 | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.57 |
| best-net half-life | 10 | 60 |
| style R² | 0.06 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.51 | **-0.49** | -0.11 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.51 | -0.49 | -0.11 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.01 | -0.04 | 0.05 | 0.00 | -0.14 | -0.10 | -0.13 | 0.01 | 0.11 | 0.14 | 0.12 | 0.14 | -0.06 | 0.06 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | -0.51 | -5.35% | 2.82% | 22.4% |
| 2 | -1.07 | -0.57 | -4.25% | 1.73% | 13.7% |
| 5 | -0.99 | -0.55 | -3.36% | 1.24% | 9.8% |
| 10 | -0.98 | -0.59 | -2.93% | 0.91% | 7.2% |
| 20 | -1.01 | -0.67 | -2.76% | 0.67% | 5.3% |
| 40 | -1.03 | -0.74 | -2.63% | 0.50% | 4.0% |
| 60 | -0.99 | -0.71 | -2.43% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.11 | -0.12 | -0.12 | -0.07 | -0.08 | -0.11 | -0.10 | -0.08 | -0.04 | -0.05 | -0.05 | -0.09 | -0.09 | -0.10 | -0.09 | -0.10 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.32 | -0.49 | 0.32 | -0.49 | 0.04 | -0.39 |
| 2013 | -0.31 | -0.94 | -1.79 | -0.94 | -1.79 | -0.19 | -0.59 |
| 2014 | -0.13 | -0.99 | -1.95 | -0.99 | -1.95 | -1.19 | -1.63 |
| 2015 | -0.41 | -2.75 | -3.55 | -2.75 | -3.55 | -2.13 | -2.50 |
| 2016 | -0.06 | -0.05 | -0.61 | -0.05 | -0.61 | -0.10 | -0.46 |
| 2017 | 0.23 | -0.34 | -1.16 | -0.34 | -1.16 | -1.13 | -1.54 |
| 2018 | -0.18 | -1.05 | -1.87 | -1.05 | -1.87 | -0.38 | -0.81 |
| 2019 | -0.11 | 1.00 | 0.18 | 1.00 | 0.18 | 1.39 | 0.98 |
| 2020 | 0.06 | -0.00 | -0.70 | -0.00 | -0.70 | -0.60 | -0.94 |
| 2021 | 0.06 | -0.72 | -1.16 | -0.72 | -1.16 | -1.35 | -1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.51

- Top 1% of name-days: 59% of the gross P&L (13% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -1.77% against -2.28%).
- Against the market: long side -1.55% a year (Sharpe -0.34), short side -0.74% (Sharpe -0.19; positive = its names lagged the market); long share 68%. Raw: long 6.34%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.03% | -0.01 | 0.37 |
| mid | 107% | -2.43% | -0.83 | 0.33 |
| high | -8% | 0.18% | 0.09 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.454% | 19.9% | 116 |
| OPK@2007-06-13 | OPK | -0.220% | 9.6% | 1251 |
| ASPS@2009-08-10 | ASPS | 0.207% | -9.1% | 624 |
| ZONA@2004-01-02 | RPRX | -0.202% | 8.8% | 113 |
| UNT@2004-01-02 | UNT | -0.192% | 8.4% | 302 |
| SPN@2004-01-02 | SPN | -0.186% | 8.2% | 260 |
| ECA@2004-01-02 | ECA | -0.181% | 8.0% | 357 |
| MDCA@2004-01-02 | MDCA | -0.175% | 7.7% | 107 |
| EVER@2018-06-28 | EVER | 0.168% | -7.4% | 241 |
| ITCI@2014-01-31 | ITCI | 0.159% | -7.0% | 275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.08212 | -62.3% | -5.1161% | 22.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00845 | 199.7% | -1.6877% | 7.4% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.06049 | -25.9% | -1.5652% | 6.9% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.04777 | -27.7% | -1.3249% | 5.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.02448 | -44.1% | -1.0793% | 4.7% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | -0.04376 | 21.7% | -0.9509% | 4.2% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.02542 | 35.7% | 0.9066% | -4.0% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | 0.03441 | -26.3% | -0.9044% | 4.0% |  |
| 2016-04-28 | AVII@2004-01-02 | SRPT | 0.04171 | 19.5% | 0.8126% | -3.6% |  |
| 2016-08-02 | EIGI@2013-10-25 | EIGI | -0.03428 | -23.3% | 0.7998% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.14 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **31,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
