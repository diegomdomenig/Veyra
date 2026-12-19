# r2_in61_gift_family_transfer__wide_h250

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account of any nature but a charity's (the stock stays in the insider's reported holdings) dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 250.

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 166% / 17% / 76% |
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -1.30 |
| IC t-stat (Newey-West, 10 lags) | -4.16 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.47 |
| residual Sharpe after momentum and reversal | 0.56 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.57 |
| rank IC x 100 | -0.51 | -0.12 |
| IC t-stat | -4.16 | -1.43 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.48 |
| Sharpe, gross, best-net half-life | 0.68 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.56** | 0.04 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.68 | 0.56 | 0.04 | 0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.02 | -0.05 | 0.06 | 0.01 | 0.12 | -0.12 | 0.16 | -0.01 | -0.13 | -0.09 | -0.12 | -0.09 | 0.15 | 0.07 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.68 | 0.22% | 0.31% | 2.4% |
| 2 | 0.19 | 0.64 | 0.21% | 0.27% | 2.1% |
| 5 | 0.16 | 0.60 | 0.18% | 0.25% | 2.0% |
| 10 | 0.13 | 0.57 | 0.15% | 0.25% | 1.9% |
| 20 | 0.10 | 0.53 | 0.12% | 0.24% | 1.9% |
| 40 | 0.08 | 0.50 | 0.09% | 0.23% | 1.8% |
| 60 | 0.06 | 0.48 | 0.07% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.51 | -0.52 | -0.51 | -0.52 | -0.52 | -0.51 | -0.51 | -0.52 | -0.51 | -0.52 | -0.52 | -0.52 | -0.53 | -0.53 | -0.52 | -0.53 | -0.53 | -0.53 | -0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.61 | -0.14 | -0.70 | -0.14 | -0.70 | -0.14 | -0.70 |
| 2013 | -0.51 | -1.82 | -2.42 | -1.82 | -2.42 | -1.82 | -2.42 |
| 2014 | -0.70 | 0.40 | -0.18 | 0.40 | -0.18 | 0.40 | -0.18 |
| 2015 | -0.65 | 0.08 | -0.38 | 0.08 | -0.38 | 0.08 | -0.38 |
| 2016 | 0.08 | 0.62 | 0.16 | 0.62 | 0.16 | 0.62 | 0.16 |
| 2017 | -0.70 | 1.43 | 0.82 | 1.43 | 0.82 | 1.43 | 0.82 |
| 2018 | -0.12 | 1.09 | 0.60 | 1.09 | 0.60 | 1.09 | 0.60 |
| 2019 | -0.71 | 0.85 | 0.37 | 0.85 | 0.37 | 0.85 | 0.37 |
| 2020 | -0.59 | 2.39 | 1.98 | 2.39 | 1.98 | 2.39 | 1.98 |
| 2021 | -0.59 | 0.72 | 0.26 | 0.72 | 0.26 | 0.72 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 166% of the gross P&L (17% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 0.83% against 0.78%).
- Against the market: long side 0.85% a year (Sharpe 0.61), short side -0.07% (Sharpe -0.07; positive = its names lagged the market); long share 109%. Raw: long 8.71%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.40% | 0.55 | 0.22 |
| mid | -19% | -0.15% | -0.20 | 0.30 |
| high | 68% | 0.53% | 0.64 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.090% | 11.5% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.067% | 8.6% | 1133 |
| W@2014-10-02 | W | 0.062% | 8.0% | 1574 |
| ENTG@2004-01-02 | ENTG | 0.058% | 7.4% | 2517 |
| POOL@2004-01-02 | POOL | 0.056% | 7.1% | 2517 |
| CMN@2004-01-02 |  | 0.055% | 7.1% | 2390 |
| PAYC@2014-04-15 | PAYC | 0.055% | 7.0% | 1701 |
| FB@2012-05-18 | FB | 0.049% | 6.3% | 2162 |
| TRUP@2014-07-18 | TRUP | 0.049% | 6.3% | 946 |
| XLNX@2004-01-02 | XLNX | 0.049% | 6.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00272 | 79.9% | 0.2177% | 2.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00227 | 88.3% | 0.2006% | 2.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00259 | 75.0% | 0.1943% | 2.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00228 | 83.0% | 0.1889% | 2.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00260 | 61.9% | 0.1609% | 2.1% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00255 | 60.5% | 0.1542% | 2.0% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | 0.00256 | -59.7% | -0.1529% | -2.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00264 | 57.0% | 0.1507% | 1.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00230 | -64.1% | -0.1477% | -1.9% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00215 | 66.3% | 0.1428% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.78 | -0.49 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **85,507**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
