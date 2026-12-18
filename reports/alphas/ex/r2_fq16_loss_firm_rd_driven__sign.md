# r2_fq16_loss_firm_rd_driven__sign

Loss firms: +1 where R&D covers the whole loss (OI + R&D >= 0), -1 where the firm loses money before R&D.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.87 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.04 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 13% / 42% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 3.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.71 |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 3.00% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.93% / -0.31% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.76 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.86 | 0.70 |
| residual Sharpe after momentum and reversal | 0.87 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.92 |
| rank IC x 100 | 0.50 | 0.73 |
| IC t-stat | 3.44 | 4.42 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.14 |
| Sharpe, gross, best-net half-life | 0.87 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 | 0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.87 | **0.87** | 0.19 | -0.07 | 0.05 |
| unsmoothed (h0) | 0.86 | 0.86 | 0.14 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.01 | -0.01 | 0.03 | -0.04 | 0.16 | 0.07 | 0.15 | 0.06 | -0.17 | -0.19 | -0.05 | -0.12 | 0.17 | 0.09 | 0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.68 | 0.86 | 2.97% | 0.53% | 4.2% |
| 2 | 0.70 | 0.87 | 3.05% | 0.49% | 3.9% |
| 5 | 0.67 | 0.83 | 2.90% | 0.47% | 3.8% |
| 10 | 0.60 | 0.77 | 2.62% | 0.46% | 3.7% |
| 20 | 0.59 | 0.76 | 2.56% | 0.46% | 3.6% |
| 40 | 0.70 | 0.86 | 3.00% | 0.44% | 3.5% |
| 60 | 0.71 | 0.87 | 3.00% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.49 | 0.49 | 0.45 | 0.47 | 0.45 | 0.44 | 0.45 | 0.40 | 0.41 | 0.39 | 0.38 | 0.37 | 0.36 | 0.36 | 0.36 | 0.38 | 0.39 | 0.39 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.00 | 1.68 | 1.53 | 1.79 | 1.63 | 1.68 | 1.53 |
| 2013 | -0.35 | 0.09 | -0.08 | 0.45 | 0.26 | 0.09 | -0.08 |
| 2014 | 0.66 | 0.44 | 0.29 | 0.50 | 0.33 | 0.44 | 0.29 |
| 2015 | -0.12 | 1.34 | 1.17 | 1.08 | 0.90 | 1.34 | 1.17 |
| 2016 | 0.21 | -0.77 | -0.97 | 0.23 | 0.02 | -0.77 | -0.97 |
| 2017 | -0.06 | -0.89 | -1.06 | -1.03 | -1.21 | -0.89 | -1.06 |
| 2018 | 1.98 | 3.17 | 3.01 | 2.73 | 2.55 | 3.17 | 3.01 |
| 2019 | -0.47 | -1.36 | -1.54 | -1.78 | -1.97 | -1.36 | -1.54 |
| 2020 | 0.66 | 1.80 | 1.64 | 1.60 | 1.40 | 1.80 | 1.64 |
| 2021 | 1.54 | 2.27 | 2.11 | 2.42 | 2.23 | 2.27 | 2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.87

- Top 1% of name-days: 56% of the gross P&L (13% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 3.96% against 3.68%).
- Against the market: long side 3.93% a year (Sharpe 0.58), short side -0.31% (Sharpe -0.05; positive = its names lagged the market); long share 109%. Raw: long 11.79%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.88% | 0.68 | 0.41 |
| mid | 4% | 0.16% | 0.06 | 0.36 |
| high | 45% | 1.64% | 0.79 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.390% | 10.6% | 263 |
| CRM@2004-06-23 | CRM | 0.283% | 7.7% | 1283 |
| ISIS@2004-01-02 | IONS | 0.249% | 6.8% | 2117 |
| HTI@2004-11-01 | HALO | 0.229% | 6.2% | 2121 |
| SGEN@2004-01-02 | SGEN | 0.226% | 6.1% | 2476 |
| AXSM@2015-11-19 | AXSM | 0.191% | 5.2% | 695 |
| BVSN@2004-01-02 | BVSN | -0.183% | -5.0% | 225 |
| HGSI@2004-01-02 |  | -0.182% | -4.9% | 130 |
| NKTR@2004-01-02 | NKTR | 0.181% | 4.9% | 2464 |
| AVAN@2008-04-07 | CLDX | 0.180% | 4.9% | 921 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02028 | 97.6% | -1.9798% | -5.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00704 | 230.9% | 1.6264% | 4.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00529 | 295.4% | -1.5615% | -4.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00776 | 199.7% | 1.5504% | 4.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00760 | 170.8% | -1.2986% | -3.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02099 | 54.5% | -1.1427% | -3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00820 | 130.4% | 1.0693% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00630 | 168.1% | -1.0595% | -2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01045 | -92.8% | 0.9695% | 2.6% | yes |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00993 | 95.9% | 0.9522% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.89% against 3.75%).
- Against the market: long side 3.70% a year (Sharpe 0.52), short side -0.04% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 11.56%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.73% | 0.59 | 0.41 |
| mid | 13% | 0.49% | 0.17 | 0.36 |
| high | 41% | 1.54% | 0.70 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.301% | 8.0% | 137 |
| CRM@2004-06-23 | CRM | 0.273% | 7.3% | 1043 |
| NKTR@2004-01-02 | NKTR | 0.248% | 6.6% | 2223 |
| SGEN@2004-01-02 | SGEN | 0.235% | 6.3% | 2412 |
| ISIS@2004-01-02 | IONS | 0.222% | 5.9% | 1798 |
| HGSI@2004-01-02 |  | -0.217% | -5.8% | 130 |
| HTI@2004-11-01 | HALO | 0.214% | 5.7% | 1748 |
| BVSN@2004-01-02 | BVSN | -0.213% | -5.7% | 225 |
| VRTX@2004-01-02 | VRTX | 0.195% | 5.2% | 1109 |
| ACAD@2004-05-27 | ACAD | -0.195% | -5.2% | 2236 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02445 | 97.6% | -2.3866% | -6.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00801 | 199.7% | 1.5991% | 4.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00851 | 170.8% | -1.4541% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00625 | 230.9% | 1.4432% | 3.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00466 | 295.4% | -1.3761% | -3.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00981 | 130.4% | 1.2799% | 3.4% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02337 | 54.5% | -1.2724% | -3.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01275 | 95.9% | 1.2232% | 3.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01132 | 92.4% | 1.0459% | 2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00601 | 168.1% | -1.0107% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.10 | 1.31 |

## Trials

Trials in this window, every evaluation counted: **51,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
