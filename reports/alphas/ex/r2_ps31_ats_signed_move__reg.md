# r2_ps31_ats_signed_move__reg

PS31 main with the trade size of the 09:30-15:30 minute-bar window on every day (no closing auction, no extended hours).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 12% / 20% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.51 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -2.14 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 11.5% |
| cost-model cost a year | 4.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.55 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.63 | 0.54 |
| residual Sharpe after momentum and reversal | 0.62 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.37 |
| rank IC x 100 | -0.00 | -0.05 |
| IC t-stat | -0.08 | -0.92 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.54 |
| Sharpe, gross, best-net half-life | 0.21 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.62** | 0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.63 | 0.62 | 0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.37 | -0.02 | -0.06 | 0.21 | 0.44 | -0.10 | 0.17 | 0.10 | -0.24 | -0.15 | -0.27 | -0.16 | 0.24 | 0.37 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.51 | 0.63 | -10.05% | 10.55% | 83.7% |
| 2 | -4.46 | 0.49 | -5.76% | 6.14% | 48.7% |
| 5 | -2.98 | 0.37 | -4.02% | 4.27% | 33.9% |
| 10 | -2.15 | 0.28 | -3.00% | 3.14% | 24.9% |
| 20 | -1.50 | 0.19 | -2.26% | 2.29% | 18.2% |
| 40 | -0.94 | 0.21 | -1.58% | 1.69% | 13.4% |
| 60 | -0.72 | 0.21 | -1.31% | 1.44% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.06 | -0.04 | -0.03 | 0.00 | -0.02 | -0.03 | -0.01 | -0.07 | -0.00 | -0.03 | -0.01 | -0.03 | -0.08 | -0.06 | -0.02 | 0.04 | 0.01 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.99 | -12.69 | -0.99 | -12.69 | -1.52 | -2.79 |
| 2013 | 0.12 | 1.01 | -10.65 | 1.01 | -10.65 | 0.44 | -0.93 |
| 2014 | 0.06 | -0.11 | -10.89 | -0.11 | -10.89 | -1.01 | -2.24 |
| 2015 | -0.09 | 0.15 | -9.68 | 0.15 | -9.68 | -0.31 | -1.44 |
| 2016 | 0.24 | 1.92 | -7.09 | 1.92 | -7.09 | 0.57 | -0.53 |
| 2017 | 0.08 | 1.75 | -9.90 | 1.75 | -9.90 | 1.14 | 0.05 |
| 2018 | -0.07 | -0.06 | -11.29 | -0.06 | -11.29 | 0.18 | -0.81 |
| 2019 | -0.24 | -0.00 | -10.84 | -0.00 | -10.84 | 0.15 | -0.91 |
| 2020 | 0.17 | 1.40 | -4.00 | 1.40 | -4.00 | 0.55 | -0.03 |
| 2021 | -0.06 | 0.48 | -7.72 | 0.48 | -7.72 | 0.88 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 100% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.56% against 0.74%).
- Against the market: long side 0.37% a year (Sharpe 0.47), short side 0.38% (Sharpe 0.56; positive = its names lagged the market); long share 49%. Raw: long 8.25%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.21% | 0.27 | 0.34 |
| mid | 32% | 0.24% | 0.33 | 0.34 |
| high | 40% | 0.30% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.049% | 6.6% | 1935 |
| RETA@2016-05-26 | RETA | 0.038% | 5.1% | 800 |
| AAOI@2013-09-26 | AAOI | 0.032% | 4.3% | 1501 |
| GME@2004-01-02 | GME | 0.030% | 4.0% | 2211 |
| NKTR@2004-01-02 | NKTR | 0.027% | 3.7% | 2497 |
| PCG@2004-01-02 | PCG | 0.026% | 3.5% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.026% | 3.5% | 1831 |
| AEL@2004-01-02 | AEL | -0.025% | -3.4% | 2517 |
| UNT@2004-01-02 | UNT | -0.025% | -3.4% | 1929 |
| ITCI@2014-01-31 | ITCI | -0.025% | -3.3% | 1558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00093 | 295.4% | 0.2748% | 3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2121% | -2.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00094 | 146.0% | 0.1368% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1253% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00085 | 134.8% | 0.1144% | 1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00113 | 99.8% | -0.1125% | -1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00125 | -87.3% | 0.1094% | 1.5% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00080 | 124.5% | 0.1001% | 1.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00116 | 85.2% | 0.0988% | 1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00100 | 95.9% | -0.0961% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.04 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **27,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
