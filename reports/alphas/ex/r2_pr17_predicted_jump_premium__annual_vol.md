# r2_pr17_predicted_jump_premium__annual_vol

As __annual on volume-only events (dv > 3 x its median).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 189% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.21 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.05% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.56 |
| residual Sharpe after momentum and reversal | 0.73 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.47 |
| rank IC x 100 | 0.34 | 0.04 |
| IC t-stat | 3.24 | 0.44 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.63 |
| Sharpe, gross, best-net half-life | 0.20 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.18 |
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
| -0.16 | -0.16 | 0.38 | -0.07 | -0.01 | 0.24 | 0.56 | -0.01 | 0.52 | -0.05 | -0.33 | -0.44 | -0.45 | -0.22 | 0.43 | 0.68 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.79 | -1.76% | 2.65% | 21.0% |
| 2 | -0.90 | 0.57 | -1.41% | 2.05% | 16.3% |
| 5 | -0.84 | 0.31 | -1.39% | 1.65% | 13.1% |
| 10 | -0.75 | 0.12 | -1.37% | 1.33% | 10.6% |
| 20 | -0.52 | 0.09 | -1.09% | 1.03% | 8.2% |
| 40 | -0.26 | 0.16 | -0.63% | 0.78% | 6.2% |
| 60 | -0.15 | 0.20 | -0.39% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.30 | 0.24 | 0.20 | 0.21 | 0.14 | 0.10 | 0.02 | -0.02 | -0.03 | -0.03 | -0.04 | -0.07 | -0.10 | -0.01 | 0.03 | 0.01 | 0.04 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 1.66 | -1.15 | 1.66 | -1.15 | -0.21 | -0.74 |
| 2013 | 0.38 | -0.22 | -3.03 | -0.22 | -3.03 | -1.67 | -2.40 |
| 2014 | 0.77 | 2.27 | -0.34 | 2.27 | -0.34 | -1.12 | -1.78 |
| 2015 | 0.68 | 1.47 | -0.68 | 1.47 | -0.68 | 0.85 | 0.43 |
| 2016 | 0.00 | -0.11 | -2.11 | -0.11 | -2.11 | -1.87 | -2.20 |
| 2017 | -0.02 | -0.77 | -3.26 | -0.77 | -3.26 | 1.04 | 0.55 |
| 2018 | -0.13 | -0.15 | -2.47 | -0.15 | -2.47 | 0.45 | 0.05 |
| 2019 | 0.14 | 0.54 | -1.59 | 0.54 | -1.59 | -0.13 | -0.49 |
| 2020 | 0.35 | 2.52 | 1.25 | 2.52 | 1.25 | 2.28 | 2.07 |
| 2021 | 0.61 | 0.02 | -1.54 | 0.02 | -1.54 | -0.30 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 189% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.03% against 1.14%).
- Against the market: long side 1.11% a year (Sharpe 0.85), short side 0.04% (Sharpe 0.05; positive = its names lagged the market); long share 96%. Raw: long 8.94%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.04 | 0.35 |
| mid | 44% | 0.50% | 0.58 | 0.34 |
| high | 53% | 0.60% | 0.75 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.046% | 4.0% | 2460 |
| OSTK@2004-01-02 | OSTK | 0.044% | 3.8% | 2181 |
| GIII@2004-01-02 | GIII | 0.042% | 3.6% | 2517 |
| SYNA@2004-01-02 | SYNA | 0.039% | 3.4% | 2517 |
| STRP@2013-08-01 |  | 0.035% | 3.1% | 382 |
| ICPT@2004-01-02 | ICPT | -0.035% | -3.0% | 1831 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 2.8% | 2331 |
| FSLR@2006-11-17 | FSLR | 0.032% | 2.8% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.032% | 2.8% | 1288 |
| ADNT@2016-10-31 | ADNT | 0.031% | 2.8% | 865 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00182 | 151.2% | 0.2756% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00149 | 171.6% | 0.2559% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00147 | 168.1% | 0.2479% | 2.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00106 | 229.0% | 0.2436% | 2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00165 | 146.0% | 0.2404% | 2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00173 | 114.4% | 0.1978% | 1.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00207 | -89.9% | -0.1857% | -1.6% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1573% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00118 | 130.0% | 0.1528% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1441% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.28 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **3,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
