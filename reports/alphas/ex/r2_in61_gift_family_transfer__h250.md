# r2_in61_gift_family_transfer__h250

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 250 (variant a).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 332% / 23% / 118% |
| rank IC (1 session ahead), mean | -0.0074 |
| IC information ratio, annualised | -1.55 |
| IC t-stat (Newey-West, 10 lags) | -4.98 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.47 |
| residual Sharpe after momentum and reversal | 0.53 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.54 |
| rank IC x 100 | -0.74 | -0.31 |
| IC t-stat | -4.98 | -3.11 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.46 |
| Sharpe, gross, best-net half-life | 0.62 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.19 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.53** | 0.04 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.62 | 0.53 | 0.04 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.04 | -0.02 | 0.02 | -0.00 | 0.10 | -0.06 | 0.11 | 0.01 | -0.08 | -0.06 | -0.07 | -0.06 | 0.10 | 0.03 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.62 | 0.29% | 0.32% | 2.6% |
| 2 | 0.18 | 0.57 | 0.26% | 0.28% | 2.2% |
| 5 | 0.15 | 0.52 | 0.20% | 0.26% | 2.1% |
| 10 | 0.13 | 0.49 | 0.18% | 0.25% | 2.0% |
| 20 | 0.13 | 0.49 | 0.17% | 0.24% | 1.9% |
| 40 | 0.12 | 0.48 | 0.16% | 0.23% | 1.9% |
| 60 | 0.09 | 0.45 | 0.12% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.74 | -0.73 | -0.73 | -0.75 | -0.75 | -0.75 | -0.76 | -0.76 | -0.75 | -0.75 | -0.76 | -0.76 | -0.76 | -0.77 | -0.76 | -0.76 | -0.76 | -0.77 | -0.77 | -0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.54 | -0.00 | -0.50 | -0.00 | -0.50 | -0.00 | -0.50 |
| 2013 | -0.58 | -1.07 | -1.64 | -1.07 | -1.64 | -1.07 | -1.64 |
| 2014 | -1.26 | -0.06 | -0.58 | -0.06 | -0.58 | -0.06 | -0.58 |
| 2015 | -1.05 | -0.21 | -0.58 | -0.21 | -0.58 | -0.21 | -0.58 |
| 2016 | 0.13 | 1.38 | 0.98 | 1.38 | 0.98 | 1.38 | 0.98 |
| 2017 | -1.07 | 0.72 | 0.25 | 0.72 | 0.25 | 0.72 | 0.25 |
| 2018 | -0.19 | 0.42 | 0.02 | 0.42 | 0.02 | 0.42 | 0.02 |
| 2019 | -1.17 | 0.52 | 0.13 | 0.52 | 0.13 | 0.52 | 0.13 |
| 2020 | -0.80 | 2.85 | 2.50 | 2.85 | 2.50 | 2.85 | 2.50 |
| 2021 | -0.90 | -0.05 | -0.45 | -0.05 | -0.45 | -0.05 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 332% of the gross P&L (23% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.87% against 0.86%).
- Against the market: long side 1.16% a year (Sharpe 0.66), short side -0.31% (Sharpe -0.26; positive = its names lagged the market); long share 136%. Raw: long 9.03%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.57% | 0.58 | 0.20 |
| mid | -54% | -0.46% | -0.40 | 0.28 |
| high | 88% | 0.76% | 0.72 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.168% | 19.5% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.118% | 13.7% | 1133 |
| W@2014-10-02 | W | 0.105% | 12.2% | 1574 |
| ENPH@2012-03-30 | ENPH | 0.100% | 11.6% | 989 |
| AMZN@2004-01-02 | AMZN | 0.096% | 11.1% | 2517 |
| POOL@2004-01-02 | POOL | 0.087% | 10.1% | 2517 |
| FB@2012-05-18 | FB | 0.087% | 10.1% | 2162 |
| TRUP@2014-07-18 | TRUP | 0.087% | 10.1% | 946 |
| DKS@2004-01-02 | DKS | 0.083% | 9.7% | 2517 |
| ODFL@2004-01-02 | ODFL | 0.081% | 9.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00445 | 79.9% | 0.3557% | 4.1% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00483 | 61.9% | 0.2991% | 3.5% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00455 | 65.4% | 0.2978% | 3.5% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00402 | 66.3% | 0.2667% | 3.1% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.00483 | 53.6% | 0.2592% | 3.0% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00446 | -44.2% | -0.1971% | -2.3% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00387 | 50.4% | 0.1954% | 2.3% |  |
| 2015-10-06 | EXAS@2004-01-02 | EXAS | 0.00422 | -46.1% | -0.1949% | -2.3% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00492 | -38.1% | -0.1872% | -2.2% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00441 | 42.4% | 0.1870% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.92 | -0.70 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **84,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
