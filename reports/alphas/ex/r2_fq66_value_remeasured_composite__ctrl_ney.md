# r2_fq66_value_remeasured_composite__ctrl_ney

Control (FQ66 component, FQ55c): within-industry rank of TTM revenue x median TTM operating margin over the last 4 fiscal years (3 if the oldest is past the cap) / EV; ex-financials.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.14 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 12% / -77% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.53% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.16 |
| residual Sharpe after momentum and reversal | 0.38 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.21 |
| rank IC x 100 | 0.13 | 0.36 |
| IC t-stat | 0.72 | 1.68 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.50 |
| Sharpe, gross, best-net half-life | 0.07 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.76 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.38** | -0.53 | 0.08 | 0.42 |
| unsmoothed (h0) | 0.11 | 0.38 | -0.53 | 0.08 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | -0.42 | -0.00 | 0.05 | -0.11 | -0.61 | -0.04 | -0.45 | 0.05 | 0.45 | 0.44 | 0.61 | 0.41 | -0.42 | 0.76 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.11 | -0.48% | 0.64% | 5.1% |
| 2 | -0.11 | 0.07 | -0.39% | 0.41% | 3.2% |
| 5 | -0.13 | 0.04 | -0.47% | 0.35% | 2.8% |
| 10 | -0.15 | 0.01 | -0.54% | 0.33% | 2.6% |
| 20 | -0.18 | -0.02 | -0.65% | 0.31% | 2.5% |
| 40 | -0.21 | -0.06 | -0.76% | 0.31% | 2.4% |
| 60 | -0.23 | -0.07 | -0.81% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.11 | 0.10 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.07 | 0.06 | 0.07 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.12 | -0.38 | 0.12 | -0.38 | 0.04 | -0.34 |
| 2013 | 0.80 | 0.41 | -0.06 | 0.41 | -0.06 | 0.43 | 0.08 |
| 2014 | 0.44 | -0.11 | -0.48 | -0.11 | -0.48 | -0.17 | -0.43 |
| 2015 | -0.16 | -0.27 | -0.51 | -0.27 | -0.51 | -0.31 | -0.48 |
| 2016 | 0.98 | 1.93 | 1.69 | 1.93 | 1.69 | 1.92 | 1.74 |
| 2017 | -0.15 | -0.91 | -1.19 | -0.91 | -1.19 | -0.95 | -1.15 |
| 2018 | -0.66 | -1.28 | -1.56 | -1.28 | -1.56 | -1.29 | -1.50 |
| 2019 | 0.09 | 0.85 | 0.62 | 0.85 | 0.62 | 0.84 | 0.66 |
| 2020 | -1.08 | -0.78 | -0.93 | -0.78 | -0.93 | -0.90 | -1.01 |
| 2021 | 0.98 | 1.49 | 1.29 | 1.49 | 1.29 | 1.48 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -62% of the gross P&L (12% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.51% against 0.42%).
- Against the market: long side 0.89% a year (Sharpe 0.42), short side -0.47% (Sharpe -0.22; positive = its names lagged the market); long share 211%. Raw: long 8.77%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 170% | 0.71% | 0.48 | 0.34 |
| mid | -65% | -0.27% | -0.17 | 0.33 |
| high | -4% | -0.02% | -0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.074% | -17.8% | 2273 |
| NIHD@2004-01-02 | NIHD | -0.053% | -12.8% | 420 |
| WST@2004-01-02 | WST | -0.052% | -12.5% | 2475 |
| BLDR@2005-06-22 | BLDR | 0.051% | 12.4% | 1595 |
| SPWRA@2008-09-30 | SPWR | -0.051% | -12.1% | 2290 |
| AMD@2004-01-02 | AMD | -0.050% | -12.1% | 1494 |
| POOL@2004-01-02 | POOL | -0.049% | -11.7% | 2476 |
| KLIC@2004-01-02 | KLIC | 0.048% | 11.7% | 2320 |
| AMZN@2004-01-02 | AMZN | -0.048% | -11.4% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.046% | -11.0% | 2278 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00133 | 230.9% | -0.3082% | -7.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00165 | 168.1% | -0.2773% | -6.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00232 | 87.7% | 0.2033% | 4.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00104 | 172.2% | -0.1791% | -4.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00132 | 130.0% | -0.1710% | -4.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00117 | 146.0% | 0.1704% | 4.1% |  |
| 2012-02-10 | ASYS@2004-01-02 | ASYS | 0.00935 | -17.6% | -0.1645% | -4.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00211 | 74.6% | 0.1573% | 3.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00139 | 112.4% | -0.1563% | -3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1442% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | -0.08 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **76,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
