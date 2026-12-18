# r2_fq49_owner_earnings_yield__big

The main score in the more liquid half (63-session dollar volume, previous session) only.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.05 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 269% / 12% / 264% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / -0.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | 0.00 |
| residual Sharpe after momentum and reversal | 0.14 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | 0.05 |
| rank IC x 100 | 0.01 | 0.17 |
| IC t-stat | 0.08 | 1.18 |
| P&L t-stat, gross, unsmoothed | -0.18 | 0.00 |
| Sharpe, gross, best-net half-life | -0.10 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.15 |
| best-net half-life | 2 | 2 |
| style R² | 0.69 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.06 | **0.14** | -0.47 | 0.05 | 0.32 |
| unsmoothed (h0) | -0.06 | 0.14 | -0.47 | 0.05 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.10 | -0.40 | -0.03 | 0.08 | -0.12 | -0.55 | -0.01 | -0.50 | 0.05 | 0.42 | 0.39 | 0.59 | 0.42 | -0.36 | 0.69 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | -0.06 | -1.06% | 0.59% | 4.7% |
| 2 | -0.28 | -0.10 | -1.03% | 0.40% | 3.2% |
| 5 | -0.29 | -0.13 | -1.07% | 0.35% | 2.7% |
| 10 | -0.29 | -0.14 | -1.09% | 0.32% | 2.5% |
| 20 | -0.29 | -0.14 | -1.07% | 0.29% | 2.3% |
| 40 | -0.28 | -0.14 | -1.02% | 0.28% | 2.2% |
| 60 | -0.28 | -0.14 | -1.01% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.04 | -0.04 | -0.04 | -0.06 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 | -0.06 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.07 | -0.35 | 0.07 | -0.35 | 0.05 | -0.28 |
| 2013 | 0.69 | 1.83 | 1.40 | 1.83 | 1.40 | 1.68 | 1.36 |
| 2014 | 0.64 | 0.67 | 0.31 | 0.67 | 0.31 | 0.65 | 0.38 |
| 2015 | -0.22 | -0.12 | -0.39 | -0.12 | -0.39 | -0.18 | -0.39 |
| 2016 | 0.81 | 2.42 | 2.15 | 2.42 | 2.15 | 2.32 | 2.11 |
| 2017 | -0.09 | -1.22 | -1.54 | -1.22 | -1.54 | -1.42 | -1.66 |
| 2018 | -0.25 | -0.43 | -0.71 | -0.43 | -0.71 | -0.58 | -0.79 |
| 2019 | -0.72 | -0.68 | -0.91 | -0.68 | -0.91 | -0.68 | -0.86 |
| 2020 | -1.39 | -2.04 | -2.18 | -2.04 | -2.18 | -2.12 | -2.23 |
| 2021 | 0.57 | 1.29 | 1.13 | 1.29 | 1.13 | 1.37 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.06

- Top 1% of name-days: 269% of the gross P&L (12% of the absolute contributions); top 10 names: 264%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.18% against -0.22%).
- Against the market: long side -0.20% a year (Sharpe -0.09), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 96%. Raw: long 7.68%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 202% | -0.44% | -0.23 | 0.34 |
| high | -102% | 0.22% | 0.09 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.148% | 67.6% | 2478 |
| AVII@2004-01-02 | SRPT | -0.108% | 49.5% | 2224 |
| W@2014-10-02 | W | -0.093% | 42.5% | 1573 |
| URI@2004-01-02 | URI | 0.091% | -41.8% | 2491 |
| CLF@2004-01-02 | CLF | -0.089% | 40.6% | 2219 |
| AMD@2004-01-02 | AMD | -0.083% | 37.9% | 1531 |
| CVNA@2017-04-28 | CVNA | -0.080% | 36.7% | 889 |
| NFLX@2004-01-02 | NFLX | -0.070% | 32.2% | 2387 |
| ESV@2004-01-02 |  | 0.070% | -32.0% | 1654 |
| AMZN@2004-01-02 | AMZN | -0.066% | 30.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00158 | 199.7% | -0.3165% | 14.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00235 | 99.8% | -0.2350% | 10.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00225 | 98.0% | -0.2201% | 10.1% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00298 | 73.1% | 0.2182% | -10.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00325 | -57.2% | 0.1857% | -8.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00167 | 108.0% | -0.1798% | 8.3% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00348 | 50.6% | 0.1760% | -8.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00178 | 97.6% | -0.1742% | 8.0% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00363 | 47.3% | 0.1716% | -7.9% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00311 | -50.5% | 0.1570% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.04 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **59,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
