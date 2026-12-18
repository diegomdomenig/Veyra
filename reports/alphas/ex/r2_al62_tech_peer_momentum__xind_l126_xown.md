# r2_al62_tech_peer_momentum__xind_l126_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 126, peers outside own 2-digit SIC, residual on the company's own summed return over the same 126 sessions.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.44 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.49 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / 49% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.12% / -1.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.39 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.33 | 0.27 |
| residual Sharpe after momentum and reversal | 0.44 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.36 |
| rank IC x 100 | 0.03 | -0.01 |
| IC t-stat | 0.26 | -0.12 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.91 |
| Sharpe, gross, best-net half-life | 0.50 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.15 |
| best-net half-life | 40 | 60 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.50 | **0.44** | 0.12 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.33 | 0.31 | 0.10 | -0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.00 | 0.17 | -0.07 | 0.02 | 0.05 | 0.22 | 0.01 | 0.15 | -0.05 | -0.15 | -0.17 | -0.19 | -0.17 | 0.14 | 0.10 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.33 | -1.21% | 1.71% | 13.6% |
| 2 | -0.12 | 0.35 | -0.27% | 0.80% | 6.4% |
| 5 | 0.01 | 0.39 | 0.03% | 0.58% | 4.6% |
| 10 | 0.10 | 0.42 | 0.22% | 0.47% | 3.7% |
| 20 | 0.16 | 0.45 | 0.35% | 0.40% | 3.2% |
| 40 | 0.24 | 0.50 | 0.53% | 0.36% | 2.8% |
| 60 | 0.23 | 0.49 | 0.53% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.06 | 0.06 | 0.03 | 0.05 | 0.08 | 0.11 | 0.11 | 0.08 | 0.08 | 0.07 | 0.08 | 0.09 | 0.10 | 0.10 | 0.12 | 0.11 | 0.14 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.79 | 0.46 | 0.09 | -0.97 | 0.79 | 0.46 |
| 2013 | 0.13 | 0.87 | 0.60 | 1.04 | 0.18 | 0.87 | 0.60 |
| 2014 | -0.15 | 0.35 | 0.09 | 0.78 | -0.02 | 0.35 | 0.09 |
| 2015 | 0.75 | 1.64 | 1.42 | 1.74 | 1.00 | 1.64 | 1.42 |
| 2016 | -0.31 | -0.17 | -0.46 | -0.35 | -1.28 | -0.17 | -0.46 |
| 2017 | -0.25 | 0.60 | 0.33 | -1.12 | -2.19 | 0.60 | 0.33 |
| 2018 | 0.57 | 1.59 | 1.32 | 1.35 | 0.55 | 1.59 | 1.32 |
| 2019 | -0.01 | -1.01 | -1.30 | -0.66 | -1.63 | -1.01 | -1.30 |
| 2020 | -0.33 | -0.39 | -0.64 | -0.24 | -0.89 | -0.39 | -0.64 |
| 2021 | -0.18 | 0.79 | 0.51 | 0.28 | -0.76 | 0.79 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.50

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.05% against 1.14%).
- Against the market: long side 2.12% a year (Sharpe 0.78), short side -1.00% (Sharpe -0.44; positive = its names lagged the market); long share 189%. Raw: long 10.00%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.83% | 0.69 | 0.25 |
| mid | -43% | -0.49% | -0.37 | 0.30 |
| high | 70% | 0.79% | 0.67 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.132% | 11.6% | 2434 |
| TSLA@2010-06-29 | TSLA | 0.093% | 8.2% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.091% | 7.9% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.083% | 7.3% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.082% | 7.2% | 1424 |
| NVDA@2004-01-02 | NVDA | -0.079% | -7.0% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.079% | 6.9% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.077% | 6.8% | 2517 |
| KLIC@2004-01-02 | KLIC | 0.076% | 6.7% | 2517 |
| POL@2004-01-02 | AVNT | -0.074% | -6.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00362 | 295.4% | 1.0682% | 9.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00372 | 120.1% | -0.4471% | -3.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00484 | 83.4% | -0.4035% | -3.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00415 | 87.7% | -0.3641% | -3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00242 | 145.0% | -0.3507% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00207 | 168.1% | -0.3479% | -3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00149 | 230.9% | 0.3435% | 3.0% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00697 | -48.0% | -0.3344% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00186 | 170.8% | 0.3174% | 2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00174 | 172.2% | 0.2998% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 119% of the gross P&L (12% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.65% against 0.75%).
- Against the market: long side 1.95% a year (Sharpe 0.71), short side -1.19% (Sharpe -0.53; positive = its names lagged the market); long share 258%. Raw: long 9.81%, short -9.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.55% | 0.49 | 0.25 |
| mid | -69% | -0.52% | -0.38 | 0.30 |
| high | 95% | 0.72% | 0.62 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.130% | 17.3% | 2434 |
| AVAV@2007-01-23 | AVAV | 0.108% | 14.3% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.092% | -12.2% | 2495 |
| SPWRA@2008-09-30 | SPWR | 0.092% | 12.2% | 2331 |
| AMAT@2004-01-02 | AMAT | 0.078% | 10.3% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.077% | 10.3% | 2517 |
| ITEK@2015-02-18 | RCKT | -0.074% | -9.7% | 483 |
| DXCM@2005-04-14 | DXCM | -0.067% | -8.9% | 2517 |
| PANL@2004-01-02 | OLED | 0.065% | 8.6% | 2517 |
| PTLA@2013-05-22 |  | 0.065% | 8.6% | 1446 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00478 | 295.4% | 1.4114% | 18.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00533 | 83.4% | -0.4446% | -5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00189 | 230.9% | 0.4362% | 5.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00276 | 120.1% | -0.3315% | -4.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00247 | 130.4% | -0.3222% | -4.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00353 | 87.7% | -0.3092% | -4.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00178 | 170.8% | 0.3031% | 4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00201 | 145.0% | -0.2909% | -3.9% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00603 | -48.0% | -0.2896% | -3.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00358 | 72.9% | 0.2606% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.10 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **57,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
