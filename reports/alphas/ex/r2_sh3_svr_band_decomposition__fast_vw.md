# r2_sh3_svr_band_decomposition__fast_vw

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; fast band on volume-weighted means: -(Evw2 - Evw10).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.83 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.90 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 9.5% |
| cost-model cost a year | 3.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.18 | 1.06 |
| residual Sharpe after momentum and reversal | 1.08 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.17 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.60 | 0.98 |
| P&L t-stat, gross, unsmoothed | 3.49 | 3.23 |
| Sharpe, gross, best-net half-life | 0.37 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.18 | **1.08** | 0.01 | 0.03 | 0.02 |
| unsmoothed (h0) | 1.18 | 1.08 | 0.01 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.13 | 0.03 | -0.04 | 0.23 | 0.11 | -0.13 | -0.02 | 0.07 | -0.06 | -0.07 | -0.08 | -0.04 | 0.10 | 0.13 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.83 | 1.18 | -4.95% | 5.91% | 46.9% |
| 2 | -2.66 | 0.66 | -2.81% | 3.27% | 25.9% |
| 5 | -1.90 | 0.56 | -2.07% | 2.42% | 19.2% |
| 10 | -1.33 | 0.58 | -1.53% | 1.96% | 15.5% |
| 20 | -0.93 | 0.53 | -1.18% | 1.60% | 12.7% |
| 40 | -0.66 | 0.43 | -0.95% | 1.32% | 10.5% |
| 60 | -0.55 | 0.37 | -0.86% | 1.19% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.03 | -0.10 | -0.11 | -0.10 | -0.06 | -0.06 | -0.09 | -0.07 | -0.03 | -0.01 | -0.04 | -0.01 | -0.02 | 0.01 | -0.02 | -0.04 | -0.03 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.50 | -5.32 | 1.50 | -5.32 | 0.08 | -0.84 |
| 2013 | 0.09 | 1.57 | -6.11 | 1.57 | -6.11 | 1.13 | -0.07 |
| 2014 | 0.27 | 1.92 | -4.45 | 1.92 | -4.45 | 0.65 | -0.26 |
| 2015 | 0.39 | 2.19 | -4.55 | 2.19 | -4.55 | -0.55 | -1.72 |
| 2016 | -0.03 | 2.24 | -3.99 | 2.24 | -3.99 | -0.43 | -1.64 |
| 2017 | 0.29 | 2.56 | -5.14 | 2.56 | -5.14 | 0.70 | -0.40 |
| 2018 | -0.27 | 0.02 | -6.32 | 0.02 | -6.32 | 0.23 | -0.87 |
| 2019 | -0.13 | 0.21 | -6.12 | 0.21 | -6.12 | -0.20 | -1.24 |
| 2020 | -0.12 | 0.51 | -3.45 | 0.51 | -3.45 | 0.52 | -0.12 |
| 2021 | -0.21 | 0.25 | -4.97 | 0.25 | -4.97 | 1.10 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.18

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 1.29% against 1.21%).
- Against the market: long side 0.96% a year (Sharpe 1.58), short side 0.23% (Sharpe 0.37; positive = its names lagged the market); long share 80%. Raw: long 8.83%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.02 | 0.36 |
| mid | 46% | 0.56% | 0.84 | 0.34 |
| high | 53% | 0.64% | 1.27 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.030% | -2.5% | 565 |
| HP@2004-01-02 | HP | 0.030% | 2.5% | 2517 |
| LXU@2004-01-02 | LXU | -0.030% | -2.5% | 1592 |
| TCK@2006-06-29 | TECK | 0.027% | 2.2% | 2434 |
| MGNX@2013-10-10 | MGNX | -0.025% | -2.1% | 1742 |
| SNTA@2007-02-06 | MDGL | -0.024% | -2.0% | 1319 |
| CNQ@2004-01-02 | CNQ | 0.024% | 2.0% | 2517 |
| KPTI@2013-11-06 | KPTI | -0.024% | -2.0% | 1699 |
| TLRY@2018-07-19 | TLRY | -0.024% | -2.0% | 588 |
| IRWD@2010-02-03 | IRWD | 0.023% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2079% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00061 | 281.1% | -0.1727% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00103 | 151.2% | -0.1560% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00106 | 140.1% | 0.1491% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00101 | 145.0% | -0.1465% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00072 | 199.7% | -0.1443% | -1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1282% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00073 | 170.8% | -0.1253% | -1.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00101 | 101.1% | 0.1025% | 0.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00101 | -91.8% | 0.0925% | 0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.16 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **25,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
