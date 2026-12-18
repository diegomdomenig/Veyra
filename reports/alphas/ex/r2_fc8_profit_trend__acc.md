# r2_fc8_profit_trend__acc

Acceleration of gross profitability: the latest year-on-year change of gross_profit_q / assets[1] minus the mean of the three before it.

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -200% / 12% / -14% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -0.79% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.33 |
| residual Sharpe after momentum and reversal | 0.16 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.36 |
| rank IC x 100 | 0.35 | 0.39 |
| IC t-stat | 4.20 | 4.11 |
| P&L t-stat, gross, unsmoothed | 0.72 | 1.04 |
| Sharpe, gross, best-net half-life | 0.21 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.22 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.16** | 0.16 | -0.04 | 0.18 |
| unsmoothed (h0) | 0.23 | 0.16 | 0.16 | -0.04 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | 0.01 | 0.00 | -0.05 | -0.08 | 0.37 | 0.04 | -0.03 | 0.20 | -0.17 | -0.11 | -0.08 | -0.02 | 0.10 | 0.22 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.23 | -0.37% | 0.52% | 4.1% |
| 2 | -0.18 | 0.21 | -0.32% | 0.43% | 3.4% |
| 5 | -0.16 | 0.21 | -0.28% | 0.41% | 3.2% |
| 10 | -0.14 | 0.21 | -0.25% | 0.38% | 3.0% |
| 20 | -0.14 | 0.20 | -0.26% | 0.36% | 2.9% |
| 40 | -0.20 | 0.12 | -0.37% | 0.34% | 2.7% |
| 60 | -0.26 | 0.05 | -0.49% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.33 | 0.32 | 0.32 | 0.33 | 0.32 | 0.34 | 0.33 | 0.32 | 0.31 | 0.30 | 0.30 | 0.30 | 0.28 | 0.28 | 0.29 | 0.28 | 0.28 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.05 | 2.19 | 1.70 | 2.19 | 1.70 | 2.20 | 1.81 |
| 2013 | 0.01 | -1.36 | -1.97 | -1.36 | -1.97 | -1.18 | -1.69 |
| 2014 | 0.10 | -0.40 | -1.00 | -0.40 | -1.00 | -0.14 | -0.64 |
| 2015 | 0.15 | 0.37 | -0.22 | 0.37 | -0.22 | 0.35 | -0.11 |
| 2016 | 0.30 | -0.70 | -1.30 | -0.70 | -1.30 | -0.81 | -1.27 |
| 2017 | 0.55 | 2.27 | 1.72 | 2.27 | 1.72 | 2.13 | 1.68 |
| 2018 | 0.45 | 0.61 | 0.11 | 0.61 | 0.11 | 0.18 | -0.23 |
| 2019 | 0.00 | -0.46 | -0.95 | -0.46 | -0.95 | -0.63 | -1.04 |
| 2020 | 0.12 | -0.90 | -1.17 | -0.90 | -1.17 | -0.93 | -1.15 |
| 2021 | 0.75 | 1.05 | 0.69 | 1.05 | 0.69 | 1.30 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -200% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.43% against 0.39%).
- Against the market: long side 1.16% a year (Sharpe 0.65), short side -0.77% (Sharpe -0.49; positive = its names lagged the market); long share 298%. Raw: long 9.03%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.16% | 0.17 | 0.31 |
| mid | -38% | -0.15% | -0.16 | 0.32 |
| high | 97% | 0.38% | 0.41 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.138% | -35.1% | 2285 |
| KMRT@2004-01-02 | SHLD | 0.070% | 17.7% | 1490 |
| MU@2004-01-02 | MU | 0.064% | 16.2% | 2308 |
| NAV@2004-01-02 |  | -0.061% | -15.5% | 2167 |
| NIHD@2004-01-02 | NIHD | 0.058% | 14.6% | 383 |
| SM@2004-01-02 | SM | -0.047% | -12.0% | 366 |
| RH@2012-11-02 | RH | 0.047% | 11.9% | 1775 |
| PAMT@2012-03-22 | HEAR | 0.047% | 11.8% | 882 |
| PBF@2012-12-13 | PBF | -0.046% | -11.7% | 660 |
| UARM@2005-11-18 | UA | -0.046% | -11.7% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00275 | 134.8% | -0.3709% | -9.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00210 | 151.2% | 0.3175% | 8.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00252 | 103.9% | -0.2619% | -6.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00277 | 92.7% | -0.2565% | -6.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00141 | 172.2% | 0.2432% | 6.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00184 | 130.0% | -0.2390% | -6.1% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.00784 | 25.1% | 0.1972% | 5.0% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | -0.00555 | -32.5% | 0.1805% | 4.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00265 | 67.9% | -0.1800% | -4.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00272 | -60.0% | 0.1632% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.22 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **39,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
