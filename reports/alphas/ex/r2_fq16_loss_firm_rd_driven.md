# r2_fq16_loss_firm_rd_driven

Loss firms only (TTM operating income < 0): (operating income + R&D) / average assets; a loss explained by R&D is investment, one before R&D is failure; ex-financials.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.95 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.20 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 13% / 23% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 5.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.78 |
| Sharpe, net, traded one session later | 0.79 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 3.56% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.50% / 0.70% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.81 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.87 | 0.73 |
| residual Sharpe after momentum and reversal | 0.95 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 1.07 |
| rank IC x 100 | 0.71 | 1.03 |
| IC t-stat | 4.78 | 5.77 |
| P&L t-stat, gross, unsmoothed | 2.67 | 2.18 |
| Sharpe, gross, best-net half-life | 0.94 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.68 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.94 | **0.95** | 0.13 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.87 | 0.88 | 0.12 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | -0.06 | 0.01 | 0.03 | -0.09 | 0.10 | 0.07 | 0.08 | 0.09 | -0.09 | -0.11 | 0.06 | -0.06 | 0.09 | 0.06 | 0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.70 | 0.87 | 3.40% | 0.60% | 4.7% |
| 2 | 0.73 | 0.89 | 3.52% | 0.53% | 4.2% |
| 5 | 0.72 | 0.87 | 3.44% | 0.51% | 4.0% |
| 10 | 0.69 | 0.84 | 3.31% | 0.49% | 3.9% |
| 20 | 0.69 | 0.84 | 3.26% | 0.48% | 3.8% |
| 40 | 0.78 | 0.93 | 3.62% | 0.47% | 3.7% |
| 60 | 0.78 | 0.94 | 3.56% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.71 | 0.74 | 0.71 | 0.71 | 0.70 | 0.69 | 0.68 | 0.66 | 0.66 | 0.66 | 0.65 | 0.65 | 0.62 | 0.61 | 0.62 | 0.64 | 0.63 | 0.66 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.60 | 1.47 | 1.30 | 1.15 | 1.60 | 1.47 |
| 2013 | -0.03 | 1.17 | 1.01 | 1.06 | 0.88 | 1.17 | 1.01 |
| 2014 | 1.24 | 0.61 | 0.46 | 1.05 | 0.89 | 0.61 | 0.46 |
| 2015 | 0.26 | 0.92 | 0.76 | 0.91 | 0.72 | 0.92 | 0.76 |
| 2016 | 0.02 | -1.19 | -1.38 | -0.74 | -0.94 | -1.19 | -1.38 |
| 2017 | -0.07 | -1.54 | -1.69 | -1.53 | -1.70 | -1.54 | -1.69 |
| 2018 | 2.00 | 2.70 | 2.54 | 2.40 | 2.22 | 2.70 | 2.54 |
| 2019 | 0.52 | 0.18 | 0.01 | 0.34 | 0.15 | 0.18 | 0.01 |
| 2020 | 0.90 | 2.17 | 2.01 | 1.68 | 1.48 | 2.17 | 2.01 |
| 2021 | 1.90 | 2.07 | 1.92 | 1.87 | 1.71 | 2.07 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.94

- Top 1% of name-days: 14% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 4.82% against 4.27%).
- Against the market: long side 3.50% a year (Sharpe 0.51), short side 0.70% (Sharpe 0.10; positive = its names lagged the market); long share 83%. Raw: long 11.36%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.49% | 0.48 | 0.40 |
| mid | 22% | 0.95% | 0.31 | 0.36 |
| high | 43% | 1.83% | 0.80 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.495% | 11.6% | 263 |
| ISIS@2004-01-02 | IONS | 0.308% | 7.2% | 2117 |
| HTI@2004-11-01 | HALO | 0.293% | 6.9% | 2121 |
| AXSM@2015-11-19 | AXSM | 0.255% | 6.0% | 695 |
| SGEN@2004-01-02 | SGEN | 0.247% | 5.8% | 2476 |
| CRM@2004-06-23 | CRM | 0.244% | 5.7% | 1283 |
| ITMN@2004-01-02 |  | -0.235% | -5.5% | 630 |
| PCRX@2011-02-03 | PCRX | -0.214% | -5.0% | 1409 |
| HGSI@2004-01-02 |  | -0.208% | -4.9% | 130 |
| EXAS@2004-01-02 | EXAS | -0.197% | -4.6% | 2354 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01256 | 199.7% | 2.5094% | 5.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02276 | 97.6% | -2.2219% | -5.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01024 | 168.1% | -1.7215% | -4.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03150 | 54.5% | -1.7153% | -4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00963 | 170.8% | -1.6450% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00673 | 230.9% | 1.5548% | 3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01120 | 130.4% | 1.4613% | 3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00434 | 295.4% | -1.2816% | -3.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01116 | 95.9% | 1.0710% | 2.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.01162 | -85.4% | -0.9922% | -2.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 6% of the gross P&L (13% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 4.66% against 4.25%).
- Against the market: long side 3.59% a year (Sharpe 0.50), short side 0.57% (Sharpe 0.08; positive = its names lagged the market); long share 86%. Raw: long 11.46%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.74% | 0.53 | 0.41 |
| mid | 20% | 0.84% | 0.26 | 0.36 |
| high | 39% | 1.67% | 0.67 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.473% | 11.1% | 137 |
| HTI@2004-11-01 | HALO | 0.284% | 6.7% | 1748 |
| SGEN@2004-01-02 | SGEN | 0.275% | 6.5% | 2412 |
| VRTX@2004-01-02 | VRTX | 0.264% | 6.2% | 1109 |
| ISIS@2004-01-02 | IONS | 0.248% | 5.8% | 1798 |
| HGSI@2004-01-02 |  | -0.236% | -5.6% | 130 |
| CRM@2004-06-23 | CRM | 0.233% | 5.5% | 1043 |
| AXSM@2015-11-19 | AXSM | 0.229% | 5.4% | 695 |
| ITMN@2004-01-02 |  | -0.225% | -5.3% | 630 |
| NKTR@2004-01-02 | NKTR | 0.211% | 5.0% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01356 | 199.7% | 2.7074% | 6.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02618 | 97.6% | -2.5555% | -6.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03313 | 54.5% | -1.8040% | -4.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01367 | 130.4% | 1.7826% | 4.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00990 | 170.8% | -1.6907% | -4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01003 | 168.1% | -1.6860% | -4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00663 | 230.9% | 1.5301% | 3.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01297 | 95.9% | 1.2439% | 2.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01339 | 92.4% | 1.2377% | 2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00682 | 151.2% | -1.0318% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 0.42 | 1.15 |

## Trials

Trials in this window, every evaluation counted: **50,108**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
