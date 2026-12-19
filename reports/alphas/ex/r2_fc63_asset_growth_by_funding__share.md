# r2_fc63_asset_growth_by_funding__share

-ext / dA (the share of the growth paid from outside, clipped +-3); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -537% / 12% / -20% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.05 |
| residual Sharpe after momentum and reversal | 0.09 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.18 |
| rank IC x 100 | 0.20 | 0.23 |
| IC t-stat | 3.83 | 3.48 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.16 |
| Sharpe, gross, best-net half-life | 0.10 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.12 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.09** | 0.06 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.10 | 0.09 | 0.06 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.16 | -0.11 | 0.02 | 0.00 | -0.13 | 0.11 | 0.05 | -0.03 | 0.12 | -0.02 | -0.08 | 0.19 | -0.12 | -0.03 | 0.12 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.10 | -0.59% | 0.49% | 3.9% |
| 2 | -0.48 | -0.05 | -0.75% | 0.41% | 3.3% |
| 5 | -0.55 | -0.14 | -0.86% | 0.38% | 3.1% |
| 10 | -0.60 | -0.21 | -0.94% | 0.36% | 2.9% |
| 20 | -0.66 | -0.29 | -1.03% | 0.33% | 2.6% |
| 40 | -0.70 | -0.34 | -1.06% | 0.30% | 2.4% |
| 60 | -0.68 | -0.32 | -1.01% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.17 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 | 0.11 | 0.12 | 0.12 | 0.12 | 0.14 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | -0.25 | -0.84 | -0.25 | -0.84 | -0.25 | -0.84 |
| 2013 | 0.05 | -1.30 | -1.89 | -1.30 | -1.89 | -1.30 | -1.89 |
| 2014 | 0.23 | 1.01 | 0.53 | 1.01 | 0.53 | 1.01 | 0.53 |
| 2015 | 0.38 | 0.69 | 0.22 | 0.69 | 0.22 | 0.69 | 0.22 |
| 2016 | 0.16 | -0.38 | -0.84 | -0.38 | -0.84 | -0.38 | -0.84 |
| 2017 | 0.18 | 0.18 | -0.38 | 0.18 | -0.38 | 0.18 | -0.38 |
| 2018 | 0.21 | 0.38 | -0.13 | 0.38 | -0.13 | 0.38 | -0.13 |
| 2019 | -0.22 | -1.56 | -2.04 | -1.56 | -2.04 | -1.56 | -2.04 |
| 2020 | 0.06 | 0.31 | -0.07 | 0.31 | -0.07 | 0.31 | -0.07 |
| 2021 | 0.54 | 1.29 | 0.87 | 1.29 | 0.87 | 1.29 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -537% of the gross P&L (12% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.38% against 0.16%).
- Against the market: long side 0.54% a year (Sharpe 0.34), short side -0.39% (Sharpe -0.25; positive = its names lagged the market); long share 357%. Raw: long 8.41%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | 0.19% | 0.21 | 0.29 |
| mid | -94% | -0.15% | -0.12 | 0.35 |
| high | 74% | 0.11% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.079% | -50.8% | 2238 |
| ALGN@2004-01-02 | ALGN | 0.063% | 40.7% | 2373 |
| ACAD@2004-05-27 | ACAD | -0.062% | -39.7% | 1287 |
| CVNA@2017-04-28 | CVNA | -0.062% | -39.6% | 855 |
| AMD@2004-01-02 | AMD | 0.061% | 39.3% | 1199 |
| ADBE@2004-01-02 | ADBE | 0.052% | 33.6% | 2221 |
| PTLA@2013-05-22 |  | -0.052% | -33.6% | 815 |
| CRVL@2004-01-02 | CRVL | 0.046% | 29.7% | 1671 |
| CHDN@2004-01-02 | CHDN | 0.045% | 29.0% | 1175 |
| TDG@2006-03-15 | TDG | -0.044% | -28.5% | 2068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00168 | 295.4% | -0.4970% | -31.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00163 | 281.1% | -0.4589% | -29.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00199 | 171.6% | -0.3417% | -21.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00417 | 66.2% | 0.2760% | 17.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00200 | 97.6% | -0.1953% | -12.5% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00425 | -44.4% | -0.1891% | -12.1% |  |
| 2012-06-06 | TPX@2004-01-02 | TPX | 0.00386 | -48.7% | -0.1880% | -12.1% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00337 | -55.8% | -0.1877% | -12.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00140 | 130.0% | -0.1816% | -11.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00205 | 86.9% | -0.1781% | -11.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.29 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **87,747**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
