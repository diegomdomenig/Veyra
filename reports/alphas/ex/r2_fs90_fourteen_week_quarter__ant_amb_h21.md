# r2_fs90_fourteen_week_quarter__ant_amb_h21

Anticipation alone, ambiguous predictions included, through the release and 21 more sessions.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.29 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.27 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 497% / 52% / 243% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.79 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0063 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 6.0% |
| cost-model cost a year | 3.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.88% / -2.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.34 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.01 | -0.03 |
| residual Sharpe after momentum and reversal | 0.29 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.34 |
| rank IC x 100 | -0.46 | -0.30 |
| IC t-stat | -1.79 | -2.28 |
| P&L t-stat, gross, unsmoothed | 0.05 | -0.12 |
| Sharpe, gross, best-net half-life | 0.28 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.21 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.28 | **0.29** | -0.07 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.01 | 0.09 | -0.07 | -0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.08 | -0.03 | 0.06 | -0.01 | -0.07 | -0.02 | 0.00 | 0.02 | 0.04 | 0.00 | 0.05 | -0.01 | -0.03 | 0.02 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.01 | -1.75% | 1.65% | 13.1% |
| 2 | -0.06 | 0.14 | -0.43% | 1.25% | 9.9% |
| 5 | 0.08 | 0.26 | 0.51% | 0.96% | 7.6% |
| 10 | 0.09 | 0.28 | 0.48% | 0.76% | 6.0% |
| 20 | 0.05 | 0.24 | 0.20% | 0.59% | 4.7% |
| 40 | -0.15 | 0.06 | -0.50% | 0.43% | 3.4% |
| 60 | -0.15 | 0.07 | -0.42% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.51 | -0.54 | -0.55 | -0.55 | -0.58 | -0.60 | -0.46 | -0.52 | -0.59 | -0.60 | -0.66 | -0.67 | -0.63 | -0.62 | -0.56 | -0.56 | -0.54 | -0.59 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.31 | 0.51 | 0.27 | 2.16 | 1.75 | 0.51 | 0.27 |
| 2013 | 0.31 | -0.23 | -0.47 | -1.00 | -1.31 | -0.23 | -0.47 |
| 2014 | -0.66 | 0.15 | -0.09 | 0.04 | -0.16 | 0.15 | -0.09 |
| 2015 | -1.04 | 0.70 | 0.52 | -0.03 | -0.27 | 0.70 | 0.52 |
| 2016 | 0.51 | -0.59 | -0.83 | -0.65 | -0.92 | -0.59 | -0.83 |
| 2017 | -0.07 | 0.57 | 0.39 | 0.89 | 0.63 | 0.57 | 0.39 |
| 2018 | -0.38 | 1.16 | 1.02 | 0.48 | 0.27 | 1.16 | 1.02 |
| 2019 | -1.98 | -1.03 | -1.20 | -1.09 | -1.31 | -1.03 | -1.20 |
| 2020 | 0.50 | 0.17 | -0.01 | -0.75 | -1.00 | 0.17 | -0.01 |
| 2021 | -0.59 | 1.12 | 0.93 | 0.74 | 0.46 | 1.12 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.28

- Top 1% of name-days: 497% of the gross P&L (52% of the absolute contributions); top 10 names: 243%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 1.38% against 1.48%).
- Against the market: long side 3.88% a year (Sharpe 0.68), short side -2.37% (Sharpe -0.89; positive = its names lagged the market); long share 257%. Raw: long 11.59%, short -10.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.35% | 0.09 | 0.30 |
| mid | -38% | -0.56% | -0.18 | 0.29 |
| high | 114% | 1.69% | 0.61 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | 0.850% | 57.6% | 1010 |
| SGH@2017-05-24 | SGH | 0.680% | 46.1% | 863 |
| SCS@2004-01-02 | SCS | 0.534% | 36.1% | 2396 |
| NVDA@2004-01-02 | NVDA | 0.390% | 26.4% | 2396 |
| JJSF@2004-01-02 | JJSF | 0.365% | 24.7% | 2396 |
| DLTH@2015-11-20 | DLTH | -0.341% | -23.1% | 753 |
| FOXF@2013-08-08 | FOXF | 0.328% | 22.2% | 1100 |
| WGO@2004-01-02 | WGO | 0.270% | 18.3% | 1920 |
| TEL@2007-07-02 | TEL | 0.260% | 17.6% | 2396 |
| HRL@2004-01-02 | HRL | 0.252% | 17.0% | 2396 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.13602 | 25.7% | 3.4945% | 23.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.04774 | 71.9% | 3.4344% | 23.3% |  |
| 2021-10-13 | SGH@2017-05-24 | SGH | 0.17238 | 18.1% | 3.1124% | 21.1% |  |
| 2019-10-02 | UNFI@2004-01-02 | UNFI | 0.10280 | -26.2% | -2.6931% | -18.3% |  |
| 2020-05-18 | SCS@2004-01-02 | SCS | 0.17149 | 14.3% | 2.4524% | 16.6% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | 0.04140 | -53.1% | -2.1966% | -14.9% |  |
| 2017-07-21 | RECN@2004-01-02 | RECN | 0.28659 | -7.2% | -2.0541% | -13.9% |  |
| 2020-03-16 | CHEF@2011-07-28 | CHEF | 0.04693 | -43.2% | -2.0269% | -13.7% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.03491 | 55.2% | 1.9273% | 13.1% |  |
| 2015-11-03 | SANM@2004-01-02 | SANM | 0.09834 | 18.2% | 1.7867% | 12.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 3362% of the gross P&L (57% of the absolute contributions); top 10 names: 416%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.10% against 0.11%).
- Against the market: long side 1.67% a year (Sharpe 0.22), short side -1.49% (Sharpe -0.45; positive = its names lagged the market); long share 938%. Raw: long 8.52%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 739% | 0.81% | 0.14 | 0.27 |
| mid | -2225% | -2.43% | -0.58 | 0.26 |
| high | 1586% | 1.73% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | 0.932% | 855.0% | 912 |
| SVU@2004-01-02 |  | -0.711% | -651.5% | 1013 |
| SYNA@2004-01-02 | SYNA | 0.613% | 562.0% | 2142 |
| SCS@2004-01-02 | SCS | 0.604% | 553.5% | 2142 |
| CHEF@2011-07-28 | CHEF | -0.553% | -507.5% | 703 |
| WGO@2004-01-02 | WGO | 0.516% | 473.2% | 1700 |
| FOXF@2013-08-08 | FOXF | -0.478% | -438.0% | 970 |
| DBRN@2004-01-02 | ASNA | -0.471% | -432.0% | 1096 |
| HRL@2004-01-02 | HRL | 0.451% | 413.4% | 2142 |
| UNFI@2004-01-02 | UNFI | -0.449% | -411.8% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-13 | SGH@2017-05-24 | SGH | 0.33360 | 18.1% | 6.0232% | 552.9% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30189 | -18.5% | -5.5704% | -511.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.07070 | 71.9% | 5.0858% | 466.9% |  |
| 2016-01-04 | IMKTA@2004-01-02 | IMKTA | 0.34992 | -13.0% | -4.5487% | -417.6% |  |
| 2020-04-06 | SCS@2004-01-02 | SCS | 0.39216 | 11.1% | 4.3415% | 398.6% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.16833 | 25.7% | 4.3243% | 397.0% |  |
| 2020-04-17 | SCS@2004-01-02 | SCS | 0.40968 | 9.4% | 3.8640% | 354.7% |  |
| 2019-10-02 | UNFI@2004-01-02 | UNFI | 0.13332 | -26.2% | -3.4924% | -320.6% |  |
| 2020-04-15 | SCS@2004-01-02 | SCS | 0.40598 | -8.6% | -3.4751% | -319.0% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.10967 | -29.9% | -3.2819% | -301.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.64 | -0.80 |

## Trials

Trials in this window, every evaluation counted: **62,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
