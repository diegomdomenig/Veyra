# r2_al62_tech_peer_momentum__l1_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 1 (row t-1, close timing), all peers, residual on the company's own return of t-1.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.24 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 13% / 0% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.88 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -2.57 |
| annual return, net of 5 bps | -1.97% |
| daily turnover | 18.2% |
| cost-model cost a year | 9.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / -1.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.38 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.38 |
| residual Sharpe after momentum and reversal | 0.45 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.32 |
| rank IC x 100 | 0.00 | 0.03 |
| IC t-stat | 0.04 | 0.26 |
| P&L t-stat, gross, unsmoothed | 0.91 | 1.30 |
| Sharpe, gross, best-net half-life | 0.17 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.29 | **0.45** | -0.03 | -0.11 | 0.03 |
| unsmoothed (h0) | 0.26 | 0.37 | -0.02 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.07 | -0.01 | 0.04 | -0.01 | 0.13 | 0.04 | 0.09 | 0.01 | -0.10 | -0.09 | -0.12 | -0.12 | 0.10 | 0.04 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.99 | 0.26 | -16.56% | 16.93% | 134.3% |
| 2 | -3.88 | 0.29 | -9.53% | 10.00% | 79.4% |
| 5 | -2.62 | 0.20 | -6.54% | 6.80% | 54.0% |
| 10 | -1.80 | 0.20 | -4.70% | 4.96% | 39.4% |
| 20 | -1.16 | 0.21 | -3.29% | 3.62% | 28.7% |
| 40 | -0.73 | 0.20 | -2.30% | 2.69% | 21.4% |
| 60 | -0.58 | 0.17 | -1.97% | 2.30% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.04 | -0.05 | 0.25 | -0.13 | -0.00 | -0.02 | -0.05 | 0.11 | -0.07 | 0.03 | -0.10 | -0.08 | -0.01 | -0.04 | 0.08 | 0.06 | 0.05 | 0.03 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 0.05 | -4.34 | 0.45 | -7.93 | -0.72 | -1.16 |
| 2013 | 0.02 | 1.33 | -4.23 | 1.29 | -7.54 | 2.04 | 1.05 |
| 2014 | -0.13 | 0.60 | -4.05 | 0.65 | -7.30 | 0.50 | -0.29 |
| 2015 | -0.58 | 0.52 | -4.11 | -0.43 | -7.89 | 0.53 | -0.23 |
| 2016 | 0.08 | 0.46 | -3.60 | 0.50 | -6.22 | -1.44 | -2.53 |
| 2017 | 0.97 | 0.45 | -3.61 | 1.25 | -6.50 | 0.20 | -0.75 |
| 2018 | -0.97 | -0.78 | -5.36 | -2.02 | -9.85 | 0.50 | -0.39 |
| 2019 | 0.29 | 2.54 | -1.39 | 1.79 | -5.62 | 1.46 | 0.47 |
| 2020 | 0.27 | -0.61 | -3.73 | -0.06 | -5.47 | -0.08 | -0.79 |
| 2021 | -0.47 | -1.13 | -5.22 | -0.44 | -7.19 | 0.17 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.29

- Top 1% of name-days: 46% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.55% against 0.72%).
- Against the market: long side 1.82% a year (Sharpe 0.67), short side -1.10% (Sharpe -0.40; positive = its names lagged the market); long share 254%. Raw: long 9.69%, short -8.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 0.77% | 0.60 | 0.25 |
| mid | -8% | -0.06% | -0.04 | 0.30 |
| high | 2% | 0.01% | 0.01 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTLA@2013-05-22 |  | -0.101% | -14.0% | 1431 |
| AVII@2004-01-02 | SRPT | -0.091% | -12.7% | 2328 |
| SGMO@2004-01-02 | SGMO | 0.089% | 12.4% | 1890 |
| WDC@2004-01-02 | WDC | 0.088% | 12.2% | 2517 |
| FCEL@2004-01-02 | FCEL | 0.086% | 11.9% | 273 |
| SGMS@2004-01-02 | SGMS | -0.082% | -11.5% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.079% | 11.0% | 1742 |
| PBYI@2012-10-19 | PBYI | 0.072% | 9.9% | 1911 |
| RIMM@2004-01-02 | BB | -0.071% | -9.9% | 2307 |
| JUNO@2014-12-19 |  | -0.067% | -9.3% | 533 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00672 | 199.7% | -1.3416% | -18.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00341 | 295.4% | 1.0073% | 14.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00289 | 230.9% | 0.6671% | 9.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00320 | 193.5% | 0.6186% | 8.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00491 | 120.1% | 0.5901% | 8.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00329 | 168.1% | -0.5524% | -7.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00284 | 172.2% | 0.4896% | 6.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00339 | 130.0% | -0.4402% | -6.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00426 | 89.7% | 0.3820% | 5.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00336 | 103.9% | 0.3494% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.45% against 0.62%).
- Against the market: long side 1.46% a year (Sharpe 0.54), short side -0.85% (Sharpe -0.32; positive = its names lagged the market); long share 237%. Raw: long 9.35%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | 0.77% | 0.63 | 0.25 |
| mid | -31% | -0.19% | -0.14 | 0.30 |
| high | 6% | 0.04% | 0.03 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.098% | 15.7% | 1890 |
| ICPT@2012-10-11 | ICPT | 0.090% | 14.4% | 2013 |
| PTLA@2013-05-22 |  | -0.082% | -13.1% | 1427 |
| OMER@2009-10-08 | OMER | -0.080% | -12.8% | 1742 |
| PAMT@2012-03-22 | HEAR | 0.078% | 12.5% | 567 |
| WDC@2004-01-02 | WDC | 0.070% | 11.3% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.070% | -11.2% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.070% | -11.2% | 1803 |
| WATT@2014-03-28 | WATT | -0.064% | -10.2% | 669 |
| RLYP@2013-11-15 |  | -0.063% | -10.2% | 298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00320 | 281.1% | 0.9001% | 14.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00351 | 199.7% | -0.7001% | -11.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00285 | 168.1% | -0.4791% | -7.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00250 | 145.0% | 0.3620% | 5.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00464 | 76.3% | 0.3541% | 5.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00309 | 103.9% | 0.3210% | 5.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00317 | 101.1% | -0.3201% | -5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3182% | 5.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 230.9% | 0.2831% | 4.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00317 | 87.3% | 0.2770% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.04 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **56,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
