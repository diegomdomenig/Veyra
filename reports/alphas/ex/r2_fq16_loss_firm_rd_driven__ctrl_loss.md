# r2_fq16_loss_firm_rd_driven__ctrl_loss

Control: +1 for firms with TTM operating income >= 0, -1 for loss firms (plain loss).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.13 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 313% / 15% / 88% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / -0.94% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.25 |
| residual Sharpe after momentum and reversal | -0.11 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | -0.05 |
| rank IC x 100 | 0.02 | 0.56 |
| IC t-stat | 0.12 | 3.74 |
| P&L t-stat, gross, unsmoothed | -0.79 | -0.72 |
| Sharpe, gross, best-net half-life | -0.26 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.26 | **-0.11** | -0.30 | -0.02 | 0.15 |
| unsmoothed (h0) | -0.28 | -0.17 | -0.25 | 0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.01 | -0.45 | 0.05 | 0.03 | -0.24 | -0.36 | 0.02 | -0.28 | 0.11 | 0.34 | 0.36 | 0.68 | 0.35 | -0.33 | 0.63 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | -0.28 | -1.68% | 0.48% | 3.8% |
| 2 | -0.47 | -0.28 | -1.61% | 0.39% | 3.1% |
| 5 | -0.48 | -0.30 | -1.64% | 0.37% | 2.9% |
| 10 | -0.49 | -0.32 | -1.69% | 0.35% | 2.8% |
| 20 | -0.49 | -0.31 | -1.67% | 0.35% | 2.8% |
| 40 | -0.46 | -0.29 | -1.59% | 0.35% | 2.8% |
| 60 | -0.44 | -0.26 | -1.51% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.01 | 0.01 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.00 | 0.00 | -0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.53 | -0.22 | -0.46 | -0.05 | -0.34 | -0.22 | -0.46 |
| 2013 | -0.10 | -0.42 | -0.67 | -0.63 | -0.96 | -0.42 | -0.67 |
| 2014 | -0.67 | -0.79 | -0.98 | -0.78 | -1.01 | -0.79 | -0.98 |
| 2015 | -0.50 | 0.31 | 0.15 | 0.30 | 0.10 | 0.31 | 0.15 |
| 2016 | 0.94 | 1.28 | 1.11 | 1.49 | 1.28 | 1.28 | 1.11 |
| 2017 | 0.42 | -1.30 | -1.50 | -1.08 | -1.33 | -1.30 | -1.50 |
| 2018 | -0.28 | -1.77 | -1.96 | -1.75 | -1.99 | -1.77 | -1.96 |
| 2019 | 0.27 | -0.17 | -0.35 | -0.10 | -0.32 | -0.17 | -0.35 |
| 2020 | -0.53 | -1.65 | -1.78 | -1.90 | -2.06 | -1.65 | -1.78 |
| 2021 | 1.16 | 2.05 | 1.90 | 1.76 | 1.58 | 2.05 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.26

- Top 1% of name-days: 313% of the gross P&L (15% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.45% against -0.91%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side -0.94% (Sharpe -0.25; positive = its names lagged the market); long share 2%. Raw: long 7.85%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | 0.25% | 0.15 | 0.37 |
| mid | 76% | -0.69% | -0.43 | 0.34 |
| high | 52% | -0.48% | -0.45 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.122% | 13.3% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.100% | 10.9% | 2456 |
| DXCM@2005-04-14 | DXCM | -0.092% | 10.1% | 2480 |
| PANW@2012-07-20 | PANW | -0.078% | 8.5% | 2081 |
| W@2014-10-02 | W | -0.077% | 8.4% | 1574 |
| AVII@2004-01-02 | SRPT | -0.074% | 8.1% | 2328 |
| ISIS@2004-01-02 | IONS | -0.068% | 7.4% | 2517 |
| RUN@2015-08-05 | RUN | -0.067% | 7.3% | 1300 |
| EXAS@2004-01-02 | EXAS | -0.065% | 7.1% | 2430 |
| SPWRA@2008-09-30 | SPWR | -0.064% | 7.0% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01023 | 38.4% | -0.3931% | 4.3% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00905 | 39.7% | -0.3595% | 3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00346 | 97.6% | -0.3376% | 3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00164 | 199.7% | -0.3271% | 3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00173 | 170.8% | -0.2949% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00171 | 168.1% | -0.2881% | 3.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00322 | 86.9% | -0.2796% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00080 | 295.4% | -0.2371% | 2.6% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00447 | 51.7% | -0.2310% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2289% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 331% of the gross P&L (14% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.44% against -0.95%).
- Against the market: long side -0.11% a year (Sharpe -0.06), short side -0.89% (Sharpe -0.24; positive = its names lagged the market); long share 11%. Raw: long 7.76%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | 0.24% | 0.14 | 0.37 |
| mid | 66% | -0.63% | -0.40 | 0.34 |
| high | 59% | -0.57% | -0.51 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.117% | 12.2% | 2514 |
| DXCM@2005-04-14 | DXCM | -0.083% | 8.7% | 2480 |
| TSLA@2010-06-29 | TSLA | -0.082% | 8.5% | 2456 |
| AVII@2004-01-02 | SRPT | -0.074% | 7.8% | 2305 |
| PANW@2012-07-20 | PANW | -0.073% | 7.7% | 2081 |
| CRM@2004-06-23 | CRM | -0.072% | 7.5% | 2517 |
| CENX@2004-01-02 | CENX | -0.069% | 7.2% | 1931 |
| W@2014-10-02 | W | -0.068% | 7.1% | 1574 |
| RUN@2015-08-05 | RUN | -0.058% | 6.0% | 1300 |
| EXAS@2004-01-02 | EXAS | -0.057% | 6.0% | 2428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00937 | 38.4% | -0.3601% | 3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00176 | 199.7% | -0.3509% | 3.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00347 | 97.6% | -0.3392% | 3.6% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00832 | 39.7% | -0.3307% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00168 | 168.1% | -0.2829% | 3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00240 | 114.4% | -0.2746% | 2.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00316 | 86.9% | -0.2743% | 2.9% |  |
| 2012-02-16 | ITRI@2004-01-02 | ITRI | -0.01320 | 20.2% | -0.2673% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00089 | 295.4% | -0.2637% | 2.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00268 | 87.0% | -0.2334% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | -0.09 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **29,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
