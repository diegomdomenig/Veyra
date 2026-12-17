# r2_ps6_rev_ex_jump__1530_k10

__1530 over day t and t-1 .. t-9 (k = 10).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 12.3% |
| cost-model cost a year | 3.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 1.04% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.64 |
| residual Sharpe after momentum and reversal | 0.54 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.67 |
| rank IC x 100 | 0.19 | 0.25 |
| IC t-stat | 1.43 | 1.45 |
| P&L t-stat, gross, unsmoothed | 2.47 | 1.89 |
| Sharpe, gross, best-net half-life | 0.74 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.46 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.54** | -0.01 | 0.69 | 0.67 |
| unsmoothed (h0) | 0.92 | 0.54 | -0.01 | 0.69 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | 0.05 | -0.13 | 0.07 | 0.21 | -0.25 | -0.55 | -0.09 | -0.24 | 0.14 | 0.24 | 0.17 | 0.06 | -0.04 | 0.46 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.92 | -2.49% | 5.16% | 41.0% |
| 2 | -0.11 | 0.87 | -0.33% | 2.69% | 21.3% |
| 5 | 0.06 | 0.82 | 0.17% | 2.00% | 15.8% |
| 10 | 0.13 | 0.74 | 0.38% | 1.54% | 12.3% |
| 20 | 0.07 | 0.55 | 0.22% | 1.17% | 9.3% |
| 40 | -0.05 | 0.31 | -0.15% | 0.90% | 7.1% |
| 60 | -0.13 | 0.19 | -0.41% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.00 | 0.03 | 0.03 | 0.02 | 0.04 | 0.03 | 0.03 | 0.03 | 0.08 | 0.10 | 0.04 | -0.06 | -0.11 | -0.16 | -0.11 | -0.10 | -0.13 | -0.11 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 0.98 | -3.02 | 0.98 | -3.02 | 1.35 | 0.27 |
| 2013 | 0.42 | 3.67 | -0.95 | 3.67 | -0.95 | 1.29 | -0.02 |
| 2014 | -0.13 | -0.23 | -3.00 | -0.23 | -3.00 | -0.91 | -1.72 |
| 2015 | -0.04 | 0.33 | -2.18 | 0.33 | -2.18 | -0.16 | -0.88 |
| 2016 | 0.23 | 0.56 | -2.15 | 0.56 | -2.15 | 1.60 | 0.73 |
| 2017 | 1.03 | 2.82 | -0.55 | 2.82 | -0.55 | 2.05 | 0.95 |
| 2018 | -0.04 | 0.39 | -2.85 | 0.39 | -2.85 | -0.13 | -1.09 |
| 2019 | 0.15 | 0.92 | -1.85 | 0.92 | -1.85 | 2.33 | 1.47 |
| 2020 | 0.60 | 1.85 | 1.12 | 1.85 | 1.12 | 0.79 | 0.51 |
| 2021 | 0.04 | 0.21 | -1.30 | 0.21 | -1.30 | 1.12 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.97% against 2.93%).
- Against the market: long side 1.33% a year (Sharpe 0.82), short side 1.59% (Sharpe 0.97; positive = its names lagged the market); long share 46%. Raw: long 9.19%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.01% | 0.81 | 0.33 |
| mid | 37% | 1.09% | 0.84 | 0.34 |
| high | 28% | 0.83% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.040% | 1.4% | 1742 |
| CLF@2004-01-02 | CLF | -0.035% | -1.2% | 2223 |
| INSM@2004-01-02 | INSM | 0.032% | 1.1% | 2054 |
| ICPT@2004-01-02 | ICPT | -0.029% | -1.0% | 2013 |
| SNTA@2007-02-06 | MDGL | 0.027% | 0.9% | 1319 |
| TGTX@2013-05-30 | TGTX | 0.027% | 0.9% | 1558 |
| UAUA@2006-02-02 | UAL | 0.027% | 0.9% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.027% | 0.9% | 1638 |
| UNFI@2004-01-02 | UNFI | -0.026% | -0.9% | 2517 |
| CLNE@2007-05-25 | CLNE | -0.026% | -0.9% | 1136 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00096 | 281.1% | -0.2704% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00160 | 121.7% | -0.1951% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1578% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1475% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00044 | 295.4% | 0.1295% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1284% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1152% | 0.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00101 | 106.0% | -0.1069% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00100 | 99.8% | -0.0998% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00104 | 95.1% | -0.0992% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.17 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **2,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
