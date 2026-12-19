# r2_in61_gift_family_transfer__ctrl_oth

IN61 doubt-test control (IN62's gift set): code G disposals by officers and directors (people) with no GRAT nature and no matching family acquisition known by their K; per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = +1 per owner (the same sign as the family transfers), score DEC(x, H), H = 120.

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 13% / 48% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.15 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0040 / -2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.27 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.60 | 0.21 |
| residual Sharpe after momentum and reversal | 0.45 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.34 |
| rank IC x 100 | -0.20 | 0.02 |
| IC t-stat | -2.15 | 0.27 |
| P&L t-stat, gross, unsmoothed | 1.95 | 0.70 |
| Sharpe, gross, best-net half-life | 0.56 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.45** | 0.14 | 0.01 | 0.29 |
| unsmoothed (h0) | 0.60 | 0.45 | 0.14 | 0.01 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.06 | 0.02 | 0.01 | -0.10 | 0.46 | 0.03 | 0.44 | 0.01 | -0.31 | -0.33 | -0.25 | -0.28 | 0.28 | 0.38 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.60 | 0.01% | 0.45% | 3.5% |
| 2 | 0.04 | 0.56 | 0.04% | 0.37% | 2.9% |
| 5 | 0.06 | 0.56 | 0.08% | 0.34% | 2.7% |
| 10 | 0.09 | 0.56 | 0.11% | 0.32% | 2.5% |
| 20 | 0.12 | 0.57 | 0.15% | 0.30% | 2.3% |
| 40 | 0.14 | 0.56 | 0.18% | 0.27% | 2.2% |
| 60 | 0.16 | 0.56 | 0.21% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.20 | -0.21 | -0.21 | -0.22 | -0.22 | -0.21 | -0.22 | -0.21 | -0.21 | -0.22 | -0.22 | -0.23 | -0.23 | -0.23 | -0.24 | -0.23 | -0.24 | -0.24 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.36 | -0.39 | 0.36 | -0.39 | 0.71 | 0.21 |
| 2013 | -0.02 | 0.61 | -0.12 | 0.61 | -0.12 | -0.72 | -1.28 |
| 2014 | -0.34 | 1.42 | 0.66 | 1.42 | 0.66 | 0.44 | -0.07 |
| 2015 | -0.50 | 0.50 | -0.19 | 0.50 | -0.19 | 1.71 | 1.23 |
| 2016 | -0.05 | -0.90 | -1.54 | -0.90 | -1.54 | -1.09 | -1.52 |
| 2017 | -0.01 | 2.15 | 1.47 | 2.15 | 1.47 | 2.32 | 1.85 |
| 2018 | -0.17 | -0.57 | -1.17 | -0.57 | -1.17 | -0.58 | -1.03 |
| 2019 | -0.28 | -0.51 | -1.09 | -0.51 | -1.09 | 0.19 | -0.21 |
| 2020 | -0.01 | 2.09 | 1.69 | 2.09 | 1.69 | 1.54 | 1.24 |
| 2021 | -0.31 | 0.31 | -0.25 | 0.31 | -0.25 | 0.58 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 98% of the gross P&L (13% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.70% against 0.70%).
- Against the market: long side 0.71% a year (Sharpe 0.47), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.56%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.27% | 0.46 | 0.24 |
| mid | -4% | -0.03% | -0.05 | 0.32 |
| high | 66% | 0.46% | 0.54 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.039% | 5.5% | 1279 |
| CMN@2004-01-02 |  | 0.036% | 5.1% | 2390 |
| Z@2011-07-20 | Z | 0.036% | 5.1% | 2391 |
| SCSS@2004-01-02 | SNBR | 0.034% | 4.8% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.034% | 4.8% | 2517 |
| CNC@2004-01-02 | CNC | 0.033% | 4.7% | 2517 |
| MYOK@2015-10-29 |  | 0.032% | 4.6% | 797 |
| TNET@2014-03-27 | TNET | 0.032% | 4.5% | 1701 |
| STMP@2004-01-02 |  | 0.031% | 4.4% | 2475 |
| REGN@2004-01-02 | REGN | 0.029% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00176 | 168.1% | 0.2959% | 4.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00147 | 114.4% | 0.1683% | 2.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00173 | 92.5% | 0.1603% | 2.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00189 | 79.9% | 0.1507% | 2.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00190 | -74.4% | -0.1412% | -2.0% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00202 | -69.4% | -0.1404% | -2.0% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00197 | 60.5% | 0.1189% | 1.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00197 | 57.0% | 0.1124% | 1.6% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | 0.00195 | 51.5% | 0.1006% | 1.4% |  |
| 2019-08-16 | SLDB@2018-01-26 | SLDB | 0.00231 | 43.3% | 0.1001% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.70 | -0.23 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **84,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
