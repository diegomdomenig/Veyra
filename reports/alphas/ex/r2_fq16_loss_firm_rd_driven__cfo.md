# r2_fq16_loss_firm_rd_driven__cfo

Loss firms: (operating cash flow + R&D) / average assets, the cash reading of the main score.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.84 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 14% / 17% |
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 5.51 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0093 / 5.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 3.38% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.41% / 0.63% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.71 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.79 | 0.71 |
| residual Sharpe after momentum and reversal | 0.84 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.94 |
| rank IC x 100 | 0.86 | 1.20 |
| IC t-stat | 5.51 | 6.71 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.23 |
| Sharpe, gross, best-net half-life | 0.82 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.59 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.82 | **0.84** | 0.12 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.79 | 0.81 | 0.10 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | -0.10 | 0.03 | -0.01 | -0.08 | 0.06 | 0.07 | 0.02 | 0.08 | -0.09 | -0.08 | 0.12 | -0.03 | 0.09 | 0.07 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.63 | 0.79 | 3.31% | 0.59% | 4.7% |
| 2 | 0.59 | 0.74 | 3.08% | 0.52% | 4.2% |
| 5 | 0.61 | 0.76 | 3.16% | 0.50% | 4.0% |
| 10 | 0.61 | 0.75 | 3.12% | 0.49% | 3.9% |
| 20 | 0.62 | 0.76 | 3.14% | 0.48% | 3.8% |
| 40 | 0.68 | 0.82 | 3.38% | 0.46% | 3.7% |
| 60 | 0.63 | 0.78 | 3.10% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | 0.81 | 0.79 | 0.76 | 0.76 | 0.76 | 0.76 | 0.76 | 0.77 | 0.75 | 0.76 | 0.76 | 0.78 | 0.79 | 0.79 | 0.79 | 0.81 | 0.81 | 0.83 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.99 | 1.31 | 1.20 | 1.36 | 1.24 | 1.31 | 1.20 |
| 2013 | 0.65 | 0.49 | 0.36 | 0.64 | 0.47 | 0.49 | 0.36 |
| 2014 | 1.30 | 0.72 | 0.58 | 0.20 | 0.04 | 0.72 | 0.58 |
| 2015 | 0.07 | 1.19 | 1.03 | 1.23 | 1.06 | 1.19 | 1.03 |
| 2016 | 0.34 | -0.67 | -0.84 | -0.04 | -0.24 | -0.67 | -0.84 |
| 2017 | 0.13 | -1.26 | -1.40 | -1.29 | -1.46 | -1.26 | -1.40 |
| 2018 | 2.16 | 2.29 | 2.13 | 2.33 | 2.16 | 2.29 | 2.13 |
| 2019 | 0.01 | -0.99 | -1.15 | -0.56 | -0.74 | -0.99 | -1.15 |
| 2020 | 0.59 | 1.60 | 1.43 | 0.90 | 0.71 | 1.60 | 1.43 |
| 2021 | 2.36 | 3.04 | 2.89 | 2.68 | 2.51 | 3.04 | 2.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.82

- Top 1% of name-days: 14% of the gross P&L (14% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 4.39% against 4.09%).
- Against the market: long side 3.41% a year (Sharpe 0.48), short side 0.63% (Sharpe 0.09; positive = its names lagged the market); long share 84%. Raw: long 11.28%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.86% | 0.28 | 0.40 |
| mid | 26% | 1.06% | 0.33 | 0.37 |
| high | 53% | 2.17% | 0.82 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.683% | 16.7% | 223 |
| ISIS@2004-01-02 | IONS | 0.371% | 9.1% | 2037 |
| HTI@2004-11-01 | HALO | 0.287% | 7.0% | 2001 |
| SGEN@2004-01-02 | SGEN | 0.286% | 7.0% | 2476 |
| ALNY@2004-05-28 | ALNY | -0.255% | -6.2% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.241% | -5.9% | 2314 |
| CRM@2004-06-23 | CRM | 0.230% | 5.6% | 1203 |
| HGSI@2004-01-02 |  | -0.226% | -5.5% | 130 |
| ITMN@2004-01-02 |  | -0.218% | -5.3% | 630 |
| PBYI@2012-10-19 | PBYI | -0.201% | -4.9% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02178 | 199.7% | 4.3509% | 10.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02506 | 97.6% | -2.4468% | -6.0% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.05582 | 39.7% | -2.2181% | -5.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00698 | 230.9% | 1.6107% | 3.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01174 | 130.4% | 1.5306% | 3.7% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.03759 | 38.4% | -1.4450% | -3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00449 | 295.4% | -1.3257% | -3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00773 | 170.8% | -1.3200% | -3.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01404 | -92.8% | 1.3024% | 3.2% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00746 | 168.1% | -1.2544% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 6% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 4.58% against 4.15%).
- Against the market: long side 3.64% a year (Sharpe 0.49), short side 0.43% (Sharpe 0.06; positive = its names lagged the market); long share 89%. Raw: long 11.51%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 1.04% | 0.32 | 0.41 |
| mid | 26% | 1.07% | 0.31 | 0.37 |
| high | 49% | 2.04% | 0.76 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.630% | 15.2% | 137 |
| ALNY@2004-05-28 | ALNY | -0.406% | -9.8% | 2514 |
| ISIS@2004-01-02 | IONS | 0.331% | 8.0% | 1798 |
| SGEN@2004-01-02 | SGEN | 0.321% | 7.7% | 2412 |
| HTI@2004-11-01 | HALO | 0.277% | 6.7% | 1748 |
| ARNA@2004-01-02 | ARNA | -0.277% | -6.7% | 1350 |
| CRM@2004-06-23 | CRM | 0.258% | 6.2% | 1043 |
| ITMN@2004-01-02 |  | -0.250% | -6.0% | 630 |
| EXAS@2004-01-02 | EXAS | -0.243% | -5.9% | 2232 |
| HGSI@2004-01-02 |  | -0.226% | -5.5% | 130 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02465 | 199.7% | 4.9229% | 11.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02524 | 97.6% | -2.4645% | -5.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.05754 | 39.7% | -2.2864% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00834 | 230.9% | 1.9266% | 4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01278 | 130.4% | 1.6666% | 4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00901 | 170.8% | -1.5386% | -3.7% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.03982 | 38.4% | -1.5304% | -3.7% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.02501 | -49.8% | -1.2447% | -3.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01315 | -92.8% | 1.2200% | 2.9% | yes |
| 2012-02-06 | DNDN@2004-01-02 | DNDN | -0.06968 | 16.7% | -1.1606% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.48 | 1.65 |

## Trials

Trials in this window, every evaluation counted: **29,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
