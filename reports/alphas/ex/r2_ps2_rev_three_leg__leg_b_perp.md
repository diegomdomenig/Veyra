# r2_ps2_rev_three_leg__leg_b_perp

Doubt test (close panel): minus the open -> VWAP leg (3 days) net of minus the VWAP -> close leg (3 days) and -Z_3, by cross-sectional OLS.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.15 / -0.55 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.31 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 13% / 9% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -2.26 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.44 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.98 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 9.6% |
| cost-model cost a year | 3.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.15 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | -0.20 | -0.61 |
| residual Sharpe after momentum and reversal | -0.15 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.14 |
| rank IC x 100 | -0.18 | -0.31 |
| IC t-stat | -2.26 | -2.48 |
| P&L t-stat, gross, unsmoothed | -0.64 | -1.89 |
| Sharpe, gross, best-net half-life | 0.02 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.32 | **-0.15** | 0.09 | 0.23 | 0.27 |
| unsmoothed (h0) | -0.20 | -0.55 | 0.05 | 0.15 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.16 | 0.07 | -0.08 | 0.08 | 0.12 | 0.09 | -0.30 | 0.13 | -0.06 | -0.03 | 0.00 | -0.04 | -0.02 | 0.12 | 0.13 | -1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.97 | -0.20 | -12.00% | 11.39% | 90.4% |
| 2 | -3.47 | 0.15 | -6.23% | 6.25% | 49.6% |
| 5 | -2.14 | 0.30 | -3.87% | 4.16% | 33.0% |
| 10 | -1.44 | 0.32 | -2.61% | 2.95% | 23.4% |
| 20 | -1.05 | 0.23 | -1.90% | 2.06% | 16.4% |
| 40 | -0.85 | 0.10 | -1.53% | 1.45% | 11.5% |
| 60 | -0.80 | 0.02 | -1.42% | 1.20% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.04 | 0.04 | -0.03 | 0.09 | 0.12 | 0.07 | -0.04 | -0.15 | 0.08 | 0.07 | 0.10 | 0.11 | 0.05 | -0.02 | 0.06 | -0.01 | -0.02 | -0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.23 | -2.08 | 2.08 | -8.56 | -0.86 | -1.66 |
| 2013 | -0.23 | 2.06 | -1.08 | 0.69 | -11.04 | 0.30 | -0.99 |
| 2014 | -0.38 | -0.47 | -2.84 | -1.41 | -10.19 | -1.16 | -2.24 |
| 2015 | 0.02 | 0.78 | -1.27 | 0.56 | -6.65 | 0.68 | -0.21 |
| 2016 | -0.51 | -0.39 | -2.18 | -1.23 | -7.88 | -1.11 | -1.87 |
| 2017 | -0.04 | 1.34 | -1.05 | 1.35 | -7.55 | 0.09 | -0.97 |
| 2018 | 0.07 | -1.33 | -3.56 | 0.76 | -7.58 | -2.83 | -3.85 |
| 2019 | -0.39 | -0.88 | -3.05 | -1.95 | -9.62 | -0.54 | -1.48 |
| 2020 | -0.61 | 0.46 | -0.58 | -1.28 | -5.29 | 1.27 | 0.66 |
| 2021 | -0.08 | 1.51 | 0.17 | 0.28 | -4.96 | 2.12 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.32

- Top 1% of name-days: 2% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.55% against 0.59%).
- Against the market: long side 0.28% a year (Sharpe 0.27), short side 0.31% (Sharpe 0.32; positive = its names lagged the market); long share 47%. Raw: long 8.14%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.44% | 0.46 | 0.34 |
| mid | 7% | 0.04% | 0.04 | 0.33 |
| high | 19% | 0.11% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.057% | -9.7% | 2328 |
| OSTK@2004-01-02 | OSTK | 0.040% | 6.8% | 2181 |
| GME@2004-01-02 | GME | 0.034% | 5.8% | 2285 |
| ITCI@2014-01-31 | ITCI | 0.032% | 5.5% | 1595 |
| INHX@2004-06-04 |  | 0.029% | 4.9% | 40 |
| UNFI@2004-01-02 | UNFI | -0.029% | -4.9% | 2517 |
| PTLA@2013-05-22 |  | 0.028% | 4.8% | 1446 |
| UBNT@2011-10-14 | UI | -0.027% | -4.6% | 2307 |
| BWS@2004-01-02 | CAL | 0.027% | 4.6% | 2517 |
| X@2004-01-02 | X | -0.026% | -4.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00293 | 199.7% | -0.5852% | -10.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00142 | 193.5% | 0.2752% | 4.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00187 | 140.1% | 0.2616% | 4.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00181 | 130.0% | 0.2350% | 4.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00247 | 85.8% | 0.2117% | 3.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00403 | -41.2% | -0.1662% | -2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00096 | 172.2% | 0.1652% | 2.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00057 | 281.1% | -0.1590% | -2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00146 | 103.9% | 0.1516% | 2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00091 | 146.0% | 0.1332% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -38% of the gross P&L (12% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.36% against -0.35%).
- Against the market: long side -0.18% a year (Sharpe -0.19), short side -0.17% (Sharpe -0.18; positive = its names lagged the market); long share 52%. Raw: long 7.70%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | -0.03% | -0.04 | 0.33 |
| mid | 70% | -0.24% | -0.26 | 0.34 |
| high | 21% | -0.07% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BWS@2004-01-02 | CAL | 0.029% | -8.4% | 2517 |
| AER@2006-11-21 | AER | -0.029% | 8.2% | 2517 |
| LACO@2004-01-02 | GDEN | 0.029% | -8.1% | 583 |
| MDXG@2013-04-25 | MDXG | 0.028% | -7.8% | 949 |
| TLRY@2018-07-19 | TLRY | 0.026% | -7.5% | 588 |
| SNTA@2007-02-06 | MDGL | 0.025% | -7.0% | 1319 |
| SAH@2004-01-02 | SAH | 0.025% | -7.0% | 2517 |
| BECN@2004-09-23 | BECN | 0.024% | -6.8% | 2517 |
| LCI@2004-01-02 | LCI | 0.024% | -6.7% | 1639 |
| MYGN@2004-01-02 | MYGN | -0.024% | 6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00082 | 199.7% | -0.1639% | 4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00119 | 134.8% | 0.1603% | -4.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00100 | 145.0% | 0.1450% | -4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00083 | 172.2% | -0.1426% | 4.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1410% | 4.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00198 | 67.9% | 0.1343% | -3.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00150 | 87.0% | -0.1308% | 3.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00091 | 140.1% | 0.1275% | -3.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00098 | 124.5% | 0.1225% | -3.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00129 | 92.7% | -0.1194% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.22 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **78,185**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
