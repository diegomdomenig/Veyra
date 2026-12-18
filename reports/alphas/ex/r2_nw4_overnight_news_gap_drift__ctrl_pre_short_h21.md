# r2_nw4_overnight_news_gap_drift__ctrl_pre_short_h21

Control for __neg_pre_h21: -1 on every name with a focused hard article in the PRE slot (not earnings), whatever its gap, held 21, against every other name at 0 (is it the slot or the gap?).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -300% / 16% / -61% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0042 / -1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.52 |
| residual Sharpe after momentum and reversal | 0.51 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.50 |
| rank IC x 100 | 0.12 | 0.06 |
| IC t-stat | 0.95 | 0.53 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.58 |
| Sharpe, gross, best-net half-life | 0.28 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.51** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.51 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.00 | -0.20 | 0.17 | -0.16 | -0.23 | -0.05 | 0.02 | -0.08 | 0.11 | 0.03 | 0.10 | 0.23 | 0.12 | -0.12 | 0.16 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.43 | -0.93% | 1.28% | 10.1% |
| 2 | -0.55 | 0.32 | -0.77% | 0.96% | 7.7% |
| 5 | -0.49 | 0.30 | -0.68% | 0.84% | 6.7% |
| 10 | -0.41 | 0.29 | -0.57% | 0.71% | 5.7% |
| 20 | -0.28 | 0.28 | -0.41% | 0.57% | 4.5% |
| 40 | -0.14 | 0.31 | -0.22% | 0.45% | 3.6% |
| 60 | -0.12 | 0.28 | -0.19% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.11 | 0.12 | 0.16 | 0.17 | 0.18 | 0.21 | 0.22 | 0.19 | 0.22 | 0.23 | 0.22 | 0.22 | 0.21 | 0.23 | 0.23 | 0.21 | 0.22 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.14 | -1.41 | -0.14 | -1.41 | -0.48 | -0.92 |
| 2013 | -0.49 | -0.91 | -2.26 | -0.91 | -2.26 | -2.66 | -3.16 |
| 2014 | 0.35 | 1.39 | 0.01 | 1.39 | 0.01 | -0.53 | -1.03 |
| 2015 | -0.04 | 0.80 | -0.36 | 0.80 | -0.36 | -1.03 | -1.45 |
| 2016 | -0.22 | 1.22 | 0.26 | 1.22 | 0.26 | 1.71 | 1.37 |
| 2017 | 0.49 | 0.44 | -0.83 | 0.44 | -0.83 | 1.76 | 1.34 |
| 2018 | 0.65 | 2.39 | 1.23 | 2.39 | 1.23 | 2.73 | 2.31 |
| 2019 | 0.59 | -0.38 | -1.52 | -0.38 | -1.52 | -0.09 | -0.52 |
| 2020 | 0.73 | -0.05 | -0.87 | -0.05 | -0.87 | -0.05 | -0.44 |
| 2021 | -0.79 | -0.18 | -1.09 | -0.18 | -1.09 | 0.51 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: -300% of the gross P&L (16% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.56% against 0.60%).
- Against the market: long side 0.03% a year (Sharpe 0.03), short side 0.57% (Sharpe 0.33; positive = its names lagged the market); long share 5%. Raw: long 7.90%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.22% | -0.28 | 0.25 |
| mid | 127% | 0.76% | 0.88 | 0.32 |
| high | 10% | 0.06% | 0.07 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | -0.050% | -8.3% | 1579 |
| FLGT@2016-09-29 | FLGT | -0.049% | -8.3% | 442 |
| TSLA@2010-06-29 | TSLA | -0.049% | -8.2% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.047% | 7.9% | 1951 |
| CSIQ@2006-11-09 | CSIQ | -0.045% | -7.5% | 2142 |
| HRS@2004-01-02 | LHX | -0.045% | -7.5% | 2517 |
| ACM@2007-05-10 | ACM | -0.045% | -7.4% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.044% | -7.4% | 1826 |
| AAPL@2004-01-02 | AAPL | -0.044% | -7.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.043% | -7.2% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00184 | 193.5% | -0.3555% | -5.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2605% | 4.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00254 | 98.0% | -0.2492% | -4.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00194 | 124.5% | -0.2415% | -4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00113 | 199.7% | -0.2256% | -3.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00234 | -91.8% | 0.2144% | 3.6% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00194 | 103.9% | -0.2013% | -3.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00065 | 281.1% | 0.1823% | 3.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00150 | 121.7% | -0.1819% | -3.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00263 | 69.2% | -0.1817% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.07 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **45,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
