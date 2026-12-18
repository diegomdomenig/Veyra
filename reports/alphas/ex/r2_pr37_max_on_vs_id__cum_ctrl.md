# r2_pr37_max_on_vs_id__cum_ctrl

Control: minus (21-session intraday return ⟂ overnight return), no MAX.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 1.21% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.55 |
| residual Sharpe after momentum and reversal | 0.45 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.57 |
| rank IC x 100 | 0.08 | 0.04 |
| IC t-stat | 0.50 | 0.23 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.80 |
| Sharpe, gross, best-net half-life | 0.73 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.16 |
| best-net half-life | 5 | 5 |
| style R² | 0.43 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.45** | -0.08 | 0.68 | 0.56 |
| unsmoothed (h0) | 0.84 | 0.45 | -0.08 | 0.68 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.04 | -0.15 | 0.07 | 0.26 | -0.25 | -0.45 | -0.05 | -0.30 | 0.16 | 0.24 | 0.17 | 0.18 | -0.03 | 0.43 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.84 | -1.03% | 3.67% | 29.1% |
| 2 | 0.20 | 0.81 | 0.66% | 1.73% | 13.7% |
| 5 | 0.25 | 0.73 | 0.81% | 1.27% | 10.1% |
| 10 | 0.16 | 0.55 | 0.52% | 1.02% | 8.1% |
| 20 | -0.03 | 0.27 | -0.10% | 0.82% | 6.5% |
| 40 | -0.22 | 0.02 | -0.84% | 0.66% | 5.3% |
| 60 | -0.33 | -0.12 | -1.34% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.09 | 0.04 | 0.07 | 0.03 | 0.00 | 0.00 | -0.00 | 0.00 | 0.02 | -0.06 | -0.13 | -0.15 | -0.13 | -0.14 | -0.17 | -0.20 | -0.25 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.39 | 0.30 | 2.39 | 0.30 | 2.23 | 1.49 |
| 2013 | -0.02 | 0.02 | -2.48 | 0.02 | -2.48 | -0.60 | -1.51 |
| 2014 | -0.06 | -0.66 | -2.22 | -0.66 | -2.22 | -1.01 | -1.60 |
| 2015 | -0.33 | 0.07 | -1.42 | 0.07 | -1.42 | -0.10 | -0.65 |
| 2016 | 0.63 | 1.46 | -0.13 | 1.46 | -0.13 | 1.41 | 0.80 |
| 2017 | 0.46 | 1.19 | -0.86 | 1.19 | -0.86 | 0.95 | 0.18 |
| 2018 | -0.47 | -0.15 | -1.97 | -0.15 | -1.97 | -0.55 | -1.21 |
| 2019 | 0.57 | 1.61 | 0.09 | 1.61 | 0.09 | 1.79 | 1.21 |
| 2020 | -0.08 | 1.42 | 0.88 | 1.42 | 0.88 | 0.98 | 0.74 |
| 2021 | -0.07 | 1.23 | 0.26 | 1.23 | 0.26 | 1.92 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 64% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.98% against 2.89%).
- Against the market: long side 1.35% a year (Sharpe 0.69), short side 1.54% (Sharpe 0.83; positive = its names lagged the market); long share 47%. Raw: long 9.22%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.93% | 0.72 | 0.36 |
| mid | 35% | 1.00% | 0.72 | 0.34 |
| high | 33% | 0.96% | 0.64 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.055% | 1.9% | 2055 |
| TGI@2004-01-02 | TGI | 0.052% | 1.8% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.050% | -1.7% | 1951 |
| CRBP@2015-04-16 | CRBP | 0.035% | 1.2% | 859 |
| SAGE@2014-07-18 | SAGE | 0.034% | 1.2% | 1638 |
| LXU@2004-01-02 | LXU | -0.032% | -1.1% | 1592 |
| ECOM@2013-05-23 | ECOM | 0.032% | 1.1% | 673 |
| AG@2010-12-15 | AG | -0.032% | -1.1% | 2245 |
| PCR@2004-01-02 | TPC | 0.031% | 1.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.1% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00149 | 295.4% | -0.4406% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00118 | 281.1% | -0.3328% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1774% | 0.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00222 | 78.6% | -0.1743% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1728% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00132 | 130.4% | 0.1717% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1692% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00141 | 119.6% | 0.1691% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00120 | 130.0% | 0.1566% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00078 | 171.6% | 0.1339% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.11 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **18,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
