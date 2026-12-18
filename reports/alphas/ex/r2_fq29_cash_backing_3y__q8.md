# r2_fq29_cash_backing_3y__q8

As the main score over 8 quarters (at least 6; variant c).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / 23% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.79% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.65 |
| residual Sharpe after momentum and reversal | 0.64 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.56 |
| rank IC x 100 | 0.08 | -0.04 |
| IC t-stat | 0.89 | -0.41 |
| P&L t-stat, gross, unsmoothed | 2.17 | 2.08 |
| Sharpe, gross, best-net half-life | 0.66 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.41 |
| best-net half-life | 0 | 0 |
| style R² | 0.27 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.64** | 0.13 | -0.04 | 0.11 |
| unsmoothed (h0) | 0.66 | 0.64 | 0.13 | -0.04 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.04 | 0.23 | -0.03 | -0.02 | 0.10 | 0.25 | 0.07 | 0.05 | -0.04 | -0.25 | -0.28 | -0.43 | -0.20 | 0.17 | 0.27 | 0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.66 | 0.57% | 0.36% | 2.9% |
| 2 | 0.30 | 0.62 | 0.54% | 0.31% | 2.5% |
| 5 | 0.31 | 0.61 | 0.54% | 0.30% | 2.4% |
| 10 | 0.30 | 0.60 | 0.53% | 0.29% | 2.3% |
| 20 | 0.29 | 0.59 | 0.51% | 0.28% | 2.2% |
| 40 | 0.27 | 0.56 | 0.47% | 0.27% | 2.2% |
| 60 | 0.25 | 0.54 | 0.44% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.03 | 0.53 | 1.03 | 0.53 | 1.03 | 0.53 |
| 2013 | 0.11 | 0.88 | 0.39 | 0.88 | 0.39 | 0.88 | 0.39 |
| 2014 | 0.43 | 1.78 | 1.40 | 1.78 | 1.40 | 1.78 | 1.40 |
| 2015 | 0.07 | 1.06 | 0.72 | 1.06 | 0.72 | 1.06 | 0.72 |
| 2016 | -0.21 | -0.47 | -0.76 | -0.47 | -0.76 | -0.47 | -0.76 |
| 2017 | 0.01 | 0.87 | 0.48 | 0.87 | 0.48 | 0.87 | 0.48 |
| 2018 | 0.52 | 1.49 | 1.17 | 1.49 | 1.17 | 1.49 | 1.17 |
| 2019 | -0.07 | 0.10 | -0.24 | 0.10 | -0.24 | 0.10 | -0.24 |
| 2020 | -0.27 | -0.01 | -0.30 | -0.01 | -0.30 | -0.01 | -0.30 |
| 2021 | -0.07 | 0.83 | 0.50 | 0.83 | 0.50 | 0.83 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.06% against 1.18%).
- Against the market: long side 0.42% a year (Sharpe 0.24), short side 0.79% (Sharpe 0.54; positive = its names lagged the market); long share 35%. Raw: long 8.27%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.09% | 0.09 | 0.33 |
| mid | 51% | 0.61% | 0.63 | 0.33 |
| high | 41% | 0.48% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.056% | 4.7% | 2517 |
| TTD@2016-09-21 | TTD | -0.050% | -4.2% | 1070 |
| ADPT@2014-06-25 | ADPT | 0.046% | 3.9% | 442 |
| IMMU@2004-01-02 |  | 0.046% | 3.9% | 926 |
| UNT@2004-01-02 | UNT | 0.044% | 3.8% | 1929 |
| PANW@2012-07-20 | PANW | 0.043% | 3.6% | 2120 |
| WFR@2004-01-02 | SUNE | 0.042% | 3.6% | 671 |
| FTNT@2009-11-18 | FTNT | 0.042% | 3.5% | 2429 |
| CDIS@2004-01-02 | HLX | 0.040% | 3.4% | 1968 |
| BOOT@2014-10-30 | BOOT | -0.040% | -3.4% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00126 | 281.1% | 0.3541% | 3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00157 | 199.7% | -0.3130% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00205 | 146.0% | -0.2987% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00153 | 171.6% | -0.2623% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00149 | 168.1% | 0.2513% | 2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00129 | 170.8% | -0.2206% | -1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00207 | -92.8% | 0.1922% | 1.6% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1729% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00131 | 130.4% | -0.1712% | -1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00175 | 97.6% | -0.1708% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.17 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **37,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
