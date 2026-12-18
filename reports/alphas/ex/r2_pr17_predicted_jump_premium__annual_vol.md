# r2_pr17_predicted_jump_premium__annual_vol

As __annual on volume-only events (dv > 3 x its median).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 185% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.22 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.01% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.58 |
| residual Sharpe after momentum and reversal | 0.73 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.51 |
| rank IC x 100 | 0.36 | 0.05 |
| IC t-stat | 3.47 | 0.51 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.68 |
| Sharpe, gross, best-net half-life | 0.18 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.73** | 0.11 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.79 | 0.73 | 0.11 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.16 | 0.40 | -0.04 | -0.02 | 0.22 | 0.55 | -0.03 | 0.51 | -0.05 | -0.43 | -0.44 | -0.44 | -0.40 | 0.42 | 0.68 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.79 | -1.76% | 2.65% | 21.0% |
| 2 | -0.89 | 0.59 | -1.39% | 2.05% | 16.3% |
| 5 | -0.83 | 0.32 | -1.38% | 1.65% | 13.1% |
| 10 | -0.75 | 0.12 | -1.36% | 1.33% | 10.6% |
| 20 | -0.54 | 0.08 | -1.12% | 1.03% | 8.2% |
| 40 | -0.27 | 0.15 | -0.66% | 0.77% | 6.1% |
| 60 | -0.17 | 0.18 | -0.44% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.30 | 0.25 | 0.21 | 0.22 | 0.15 | 0.11 | 0.03 | -0.01 | -0.03 | -0.02 | -0.04 | -0.06 | -0.09 | -0.00 | 0.05 | 0.02 | 0.06 | 0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 1.30 | -1.54 | 1.30 | -1.54 | -0.15 | -0.68 |
| 2013 | 0.47 | 0.32 | -2.53 | 0.32 | -2.53 | -1.32 | -2.07 |
| 2014 | 0.76 | 2.28 | -0.48 | 2.28 | -0.48 | -1.05 | -1.75 |
| 2015 | 0.65 | 1.29 | -0.86 | 1.29 | -0.86 | 0.97 | 0.56 |
| 2016 | 0.04 | -0.21 | -2.21 | -0.21 | -2.21 | -1.85 | -2.18 |
| 2017 | 0.05 | -0.60 | -3.03 | -0.60 | -3.03 | 1.12 | 0.64 |
| 2018 | -0.10 | 0.06 | -2.24 | 0.06 | -2.24 | 0.55 | 0.15 |
| 2019 | 0.18 | 0.54 | -1.61 | 0.54 | -1.61 | -0.24 | -0.61 |
| 2020 | 0.36 | 2.62 | 1.34 | 2.62 | 1.34 | 2.05 | 1.84 |
| 2021 | 0.54 | -0.14 | -1.70 | -0.14 | -1.70 | -0.46 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 185% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.06% against 1.14%).
- Against the market: long side 1.08% a year (Sharpe 0.83), short side 0.07% (Sharpe 0.08; positive = its names lagged the market); long share 94%. Raw: long 8.94%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.04% | 0.04 | 0.36 |
| mid | 44% | 0.50% | 0.58 | 0.34 |
| high | 52% | 0.60% | 0.75 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.045% | 4.0% | 2460 |
| OSTK@2004-01-02 | OSTK | 0.042% | 3.7% | 2181 |
| GIII@2004-01-02 | GIII | 0.041% | 3.6% | 2517 |
| SYNA@2004-01-02 | SYNA | 0.039% | 3.4% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.034% | -3.0% | 1831 |
| STRP@2013-08-01 |  | 0.034% | 3.0% | 382 |
| BOOT@2014-10-30 | BOOT | 0.032% | 2.8% | 1288 |
| GME@2004-01-02 | GME | 0.031% | 2.7% | 2285 |
| FSLR@2006-11-17 | FSLR | 0.031% | 2.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 2.7% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00178 | 151.2% | 0.2684% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00145 | 171.6% | 0.2480% | 2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00165 | 146.0% | 0.2415% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00141 | 168.1% | 0.2365% | 2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00168 | 114.4% | 0.1918% | 1.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00202 | -89.9% | -0.1813% | -1.6% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1606% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1572% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00118 | 130.0% | 0.1531% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00084 | 170.8% | -0.1442% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.29 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **6,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
