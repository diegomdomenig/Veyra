# r2_al48_pat_grant_window_return__ctrl_nweeks

AL48 control: the number of grant weeks in the trailing 26 weeks (no return), on E_pat; 0 without one.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 110% / 12% / 18% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.46 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.23% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.35.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.34 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.96 | 0.32 |
| residual Sharpe after momentum and reversal | 1.11 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.47 |
| rank IC x 100 | -0.06 | 0.57 |
| IC t-stat | -0.70 | 3.18 |
| P&L t-stat, gross, unsmoothed | 3.04 | 1.00 |
| Sharpe, gross, best-net half-life | 0.96 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **1.11** | -0.13 | 0.02 | 0.10 |
| unsmoothed (h0) | 0.96 | 1.11 | -0.13 | 0.02 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.03 | -0.06 | 0.09 | 0.03 | -0.22 | 0.06 | -0.24 | -0.01 | 0.07 | 0.05 | 0.04 | 0.03 | -0.14 | 0.11 | 0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.96 | 1.11% | 0.50% | 4.0% |
| 2 | 0.60 | 0.92 | 1.16% | 0.36% | 2.9% |
| 5 | 0.58 | 0.87 | 1.11% | 0.32% | 2.5% |
| 10 | 0.58 | 0.86 | 1.12% | 0.29% | 2.3% |
| 20 | 0.60 | 0.88 | 1.15% | 0.28% | 2.2% |
| 40 | 0.63 | 0.90 | 1.18% | 0.26% | 2.1% |
| 60 | 0.68 | 0.96 | 1.28% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 | -0.08 | -0.08 | -0.09 | -0.09 | -0.09 | -0.09 | -0.10 | -0.11 | -0.10 | -0.10 | -0.09 | -0.09 | -0.08 | -0.09 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.91 | 0.51 | 0.91 | 0.51 | 0.78 | 0.52 |
| 2013 | 0.15 | 1.11 | 0.65 | 1.11 | 0.65 | 1.81 | 1.52 |
| 2014 | 0.53 | 1.14 | 0.73 | 1.14 | 0.73 | 0.55 | 0.28 |
| 2015 | -0.68 | 0.82 | 0.43 | 0.82 | 0.43 | 1.25 | 0.97 |
| 2016 | -0.11 | -0.21 | -0.62 | -0.21 | -0.62 | 0.32 | 0.04 |
| 2017 | 0.08 | 1.05 | 0.66 | 1.05 | 0.66 | 0.65 | 0.37 |
| 2018 | -0.16 | 1.27 | 0.81 | 1.27 | 0.81 | 1.66 | 1.34 |
| 2019 | -0.24 | 0.85 | 0.48 | 0.85 | 0.48 | 0.53 | 0.26 |
| 2020 | -0.43 | 1.39 | 1.04 | 1.39 | 1.04 | 0.83 | 0.56 |
| 2021 | 0.00 | 1.26 | 0.94 | 1.26 | 0.94 | 1.35 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 110% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.77% against 1.87%).
- Against the market: long side 2.24% a year (Sharpe 1.04), short side -0.37% (Sharpe -0.17; positive = its names lagged the market); long share 120%. Raw: long 10.11%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.68% | 0.60 | 0.24 |
| mid | -8% | -0.16% | -0.13 | 0.30 |
| high | 72% | 1.34% | 1.20 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | 0.117% | 6.3% | 2517 |
| AME@2004-01-02 | AME | -0.102% | -5.4% | 1930 |
| AOS@2004-01-02 | AOS | -0.091% | -4.9% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.088% | 4.7% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.086% | 4.6% | 2517 |
| ALNY@2004-05-28 | ALNY | 0.086% | 4.6% | 2517 |
| PCLN@2004-01-02 | BKNG | -0.084% | -4.5% | 1948 |
| PTCT@2013-06-20 | PTCT | 0.081% | 4.4% | 1826 |
| MGNX@2013-10-10 | MGNX | 0.077% | 4.1% | 1742 |
| ELY@2004-01-02 | ELY | 0.076% | 4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00201 | 281.1% | -0.5645% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00218 | 230.9% | 0.5043% | 2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00281 | 130.4% | 0.3669% | 2.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00362 | 88.3% | 0.3199% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00176 | 168.1% | 0.2954% | 1.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00386 | -74.4% | -0.2871% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00148 | 193.5% | 0.2868% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00184 | 140.1% | -0.2577% | -1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00283 | 91.1% | -0.2577% | -1.4% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00408 | 59.9% | 0.2446% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.26 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **43,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
