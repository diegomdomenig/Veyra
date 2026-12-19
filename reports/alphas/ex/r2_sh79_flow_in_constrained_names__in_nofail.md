# r2_sh79_flow_in_constrained_names__in_nofail

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) among names with no visible settlement date in the last 42 with fails >= 0.05% of shares only (gated): easy to short without a tercile cut.

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.57 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.90 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 13% / 3% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.48 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.59 | 0.44 |
| residual Sharpe after momentum and reversal | 0.57 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.68 |
| rank IC x 100 | -0.01 | -0.01 |
| IC t-stat | -0.26 | -0.11 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.39 |
| Sharpe, gross, best-net half-life | 0.63 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.68 | **0.57** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.59 | 0.42 | 0.01 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.16 | -0.05 | 0.01 | 0.01 | -0.03 | -0.02 | -0.14 | -0.06 | 0.12 | 0.00 | -0.03 | -0.00 | -0.03 | -0.03 | 0.09 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.53 | 0.59 | -2.75% | 3.14% | 24.9% |
| 2 | -1.52 | 0.54 | -1.62% | 1.95% | 15.4% |
| 5 | -1.00 | 0.65 | -1.06% | 1.50% | 11.9% |
| 10 | -0.67 | 0.68 | -0.72% | 1.19% | 9.5% |
| 20 | -0.45 | 0.66 | -0.49% | 0.96% | 7.6% |
| 40 | -0.25 | 0.64 | -0.29% | 0.79% | 6.3% |
| 60 | -0.14 | 0.63 | -0.18% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.02 | -0.01 | -0.01 | 0.03 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.04 | 0.05 | 0.06 | 0.05 | 0.07 | 0.06 | 0.03 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.05 | -1.44 | -0.76 | -4.61 | 0.31 | -0.65 |
| 2013 | 0.22 | 1.87 | -0.00 | 1.41 | -2.97 | 0.80 | -0.39 |
| 2014 | 0.51 | 1.98 | 0.59 | 3.67 | -0.09 | 0.12 | -0.41 |
| 2015 | 0.10 | 1.04 | -0.48 | 1.27 | -2.10 | 0.81 | -0.09 |
| 2016 | -0.16 | -0.19 | -1.69 | 0.84 | -2.45 | 0.22 | -0.73 |
| 2017 | -0.01 | 1.22 | -0.35 | 1.69 | -2.16 | 0.99 | 0.13 |
| 2018 | -0.19 | 1.28 | -0.25 | 0.04 | -3.40 | 1.38 | 0.46 |
| 2019 | -0.18 | 0.27 | -1.10 | -1.20 | -4.21 | 1.09 | 0.26 |
| 2020 | -0.12 | -0.03 | -0.96 | 0.15 | -1.78 | 0.12 | -0.43 |
| 2021 | -0.07 | 0.28 | -0.86 | -0.12 | -2.74 | 1.37 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.68

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 0.93% against 0.73%).
- Against the market: long side 0.81% a year (Sharpe 0.74), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 112%. Raw: long 8.68%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.06% | 0.09 | 0.34 |
| mid | 37% | 0.27% | 0.37 | 0.31 |
| high | 54% | 0.39% | 0.67 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.059% | -8.1% | 2014 |
| DERM@2014-10-03 |  | 0.037% | 5.1% | 755 |
| APA@2004-01-02 | APA | -0.033% | -4.6% | 2448 |
| ZGNX@2010-11-23 | ZGNX | -0.032% | -4.4% | 1496 |
| WNC@2004-01-02 | WNC | 0.028% | 3.9% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.028% | 3.8% | 2517 |
| PDC@2004-01-05 | PES | 0.027% | 3.7% | 817 |
| HEES@2006-01-31 | HEES | 0.027% | 3.7% | 2412 |
| CLR@2007-05-15 | CLR | -0.027% | -3.7% | 2517 |
| WXS@2005-02-16 | WEX | 0.026% | 3.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00187 | 281.1% | -0.5253% | -7.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00189 | 146.0% | -0.2753% | -3.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00188 | 120.1% | -0.2256% | -3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00110 | 170.8% | 0.1882% | 2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00056 | 295.4% | -0.1666% | -2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00154 | 98.0% | -0.1510% | -2.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00163 | -85.4% | -0.1391% | -1.9% | yes |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00185 | 61.6% | -0.1139% | -1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00097 | 112.2% | -0.1083% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00088 | 121.7% | -0.1067% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.83% against 0.64%).
- Against the market: long side 0.91% a year (Sharpe 0.78), short side -0.27% (Sharpe -0.25; positive = its names lagged the market); long share 143%. Raw: long 8.78%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.23% | 0.29 | 0.35 |
| mid | 16% | 0.10% | 0.15 | 0.31 |
| high | 48% | 0.30% | 0.52 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.043% | -6.7% | 1259 |
| HP@2004-01-02 | HP | 0.035% | 5.6% | 1467 |
| ENSG@2007-11-09 | ENSG | 0.032% | 5.1% | 2471 |
| LXU@2004-01-02 | LXU | -0.031% | -4.9% | 1086 |
| KOP@2006-02-01 | KOP | 0.030% | 4.8% | 2156 |
| EQT@2004-01-02 | EQT | 0.030% | 4.7% | 1932 |
| CTMX@2015-10-08 | CTMX | -0.030% | -4.6% | 695 |
| CHGO@2004-01-02 | BJRI | -0.028% | -4.4% | 1596 |
| ICPT@2012-10-11 | ICPT | -0.028% | -4.4% | 208 |
| APA@2004-01-02 | APA | -0.027% | -4.3% | 1987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00175 | 230.9% | -0.4039% | -6.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00106 | 281.1% | -0.2977% | -4.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00158 | 146.0% | -0.2301% | -3.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00179 | 112.2% | -0.2004% | -3.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00141 | 119.6% | -0.1688% | -2.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00147 | 101.1% | 0.1485% | 2.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00168 | 84.2% | -0.1412% | -2.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00152 | -85.4% | -0.1302% | -2.0% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00131 | -86.4% | 0.1135% | 1.8% | yes |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00147 | 76.2% | -0.1118% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.04 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **82,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
