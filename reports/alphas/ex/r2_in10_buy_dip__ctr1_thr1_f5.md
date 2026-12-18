# r2_in10_buy_dip__ctr1_thr1_f5

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, L = 5, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 147% / 47% / 12% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.39.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.89 |
| residual Sharpe after momentum and reversal | 0.93 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.87 |
| rank IC x 100 | 0.24 | 0.34 |
| IC t-stat | 1.00 | 1.69 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.77 |
| Sharpe, gross, best-net half-life | 0.62 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.29 |
| best-net half-life | 20 | 0 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.93** | -0.01 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.79 | 0.93 | -0.01 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.08 | 0.01 | -0.05 | -0.04 | 0.08 | 0.13 | 0.05 | -0.02 | -0.05 | -0.08 | -0.11 | -0.08 | 0.09 | 0.05 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.79 | 0.06% | 1.61% | 12.8% |
| 2 | -0.13 | 0.46 | -0.30% | 1.20% | 9.5% |
| 5 | -0.13 | 0.40 | -0.30% | 1.03% | 8.2% |
| 10 | 0.08 | 0.53 | 0.20% | 0.88% | 7.0% |
| 20 | 0.28 | 0.62 | 0.69% | 0.56% | 4.4% |
| 40 | 0.26 | 0.58 | 0.53% | 0.40% | 3.2% |
| 60 | 0.28 | 0.59 | 0.54% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.26 | 0.25 | 0.27 | 0.21 | 0.22 | 0.30 | 0.38 | 0.33 | 0.36 | 0.41 | 0.36 | 0.41 | 0.32 | 0.48 | 0.42 | 0.36 | 0.52 | 0.51 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.87 | -0.05 | -0.93 | -0.05 | -0.93 | 0.04 | -0.31 |
| 2013 | 0.01 | -0.88 | -1.63 | -0.88 | -1.63 | 0.87 | 0.52 |
| 2014 | -0.59 | 0.68 | -0.23 | 0.68 | -0.23 | 0.87 | 0.50 |
| 2015 | 0.72 | 1.70 | 0.97 | 1.70 | 0.97 | 0.38 | 0.07 |
| 2016 | -0.83 | 0.49 | -0.26 | 0.49 | -0.26 | -0.25 | -0.61 |
| 2017 | -0.48 | -0.23 | -1.12 | -0.23 | -1.12 | 0.65 | 0.27 |
| 2018 | -0.28 | 0.37 | -0.67 | 0.37 | -0.67 | 0.19 | -0.23 |
| 2019 | 1.29 | 1.55 | 0.64 | 1.55 | 0.64 | 2.69 | 2.33 |
| 2020 | -0.39 | 1.61 | 1.11 | 1.61 | 1.11 | 0.76 | 0.51 |
| 2021 | 2.21 | 1.76 | 1.02 | 1.76 | 1.02 | 0.07 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 147% of the gross P&L (47% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.81% against 1.82%).
- Against the market: long side 1.11% a year (Sharpe 0.46), short side 0.72% (Sharpe 0.29; positive = its names lagged the market); long share 61%. Raw: long 4.82%, short -3.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.31% | 0.76 | 0.19 |
| mid | 23% | 0.41% | 0.22 | 0.18 |
| high | 5% | 0.09% | 0.06 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.130% | 7.1% | 1060 |
| SM@2004-01-02 | SM | -0.119% | -6.6% | 1367 |
| MAXR@2017-10-10 | MAXR | -0.112% | -6.2% | 425 |
| CRC@2014-12-01 | CRC | 0.108% | 5.9% | 584 |
| ASPS@2009-08-10 | ASPS | 0.105% | 5.8% | 1321 |
| KMI@2011-02-11 | KMI | 0.104% | 5.7% | 1463 |
| AXK@2004-01-02 | AXDX | 0.104% | 5.7% | 758 |
| DBD@2004-01-02 | DBD | -0.100% | -5.5% | 1147 |
| OAS@2010-06-17 | OAS | 0.100% | 5.5% | 1134 |
| CVM@2004-01-02 | CVM | -0.094% | -5.1% | 309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-06 | UNT@2004-01-02 | UNT | 0.01899 | 31.4% | 0.5958% | 3.3% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01359 | -41.0% | -0.5568% | -3.1% |  |
| 2020-12-07 | CVM@2004-01-02 | CVM | -0.02770 | 18.5% | -0.5117% | -2.8% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01323 | -36.7% | -0.4848% | -2.7% |  |
| 2016-01-20 | ESPR@2013-06-26 | ESPR | 0.02991 | 16.1% | 0.4805% | 2.6% |  |
| 2016-01-11 | BLUE@2013-06-19 | BLUE | 0.02250 | -19.5% | -0.4383% | -2.4% |  |
| 2019-09-23 | OSTK@2004-01-02 | OSTK | -0.01710 | -25.3% | 0.4317% | 2.4% |  |
| 2017-09-25 | PLSE@2016-05-18 | PLSE | 0.01738 | 24.4% | 0.4246% | 2.3% |  |
| 2017-05-25 | AERI@2013-10-25 | AERI | -0.01156 | 34.0% | -0.3926% | -2.2% |  |
| 2013-06-04 | GIII@2004-01-02 | GIII | -0.01847 | 21.2% | -0.3921% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.16 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **41,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
