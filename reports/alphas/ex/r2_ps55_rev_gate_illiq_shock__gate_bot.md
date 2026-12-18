# r2_ps55_rev_gate_illiq_shock__gate_bot

The gate term alone within the less liquid half.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 4.14 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.51 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -2.60 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 11.9% |
| cost-model cost a year | 6.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 1.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 1.03 |
| residual Sharpe after momentum and reversal | 1.07 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 1.02 |
| rank IC x 100 | 0.19 | 0.18 |
| IC t-stat | 4.14 | 3.88 |
| P&L t-stat, gross, unsmoothed | 3.29 | 3.26 |
| Sharpe, gross, best-net half-life | 0.51 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.07** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.04 | 1.07 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.11 | -0.01 | 0.01 | -0.05 | 0.25 | 0.06 | 0.09 | 0.10 | -0.08 | -0.11 | -0.06 | -0.09 | 0.06 | 0.09 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.51 | 1.04 | -9.81% | 11.13% | 88.4% |
| 2 | -3.33 | 0.86 | -5.41% | 6.56% | 52.0% |
| 5 | -2.16 | 0.68 | -3.60% | 4.49% | 35.7% |
| 10 | -1.52 | 0.56 | -2.58% | 3.27% | 26.0% |
| 20 | -1.01 | 0.47 | -1.78% | 2.37% | 18.8% |
| 40 | -0.56 | 0.49 | -1.07% | 1.75% | 13.9% |
| 60 | -0.35 | 0.51 | -0.71% | 1.49% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.10 | 0.11 | 0.02 | 0.05 | 0.04 | 0.03 | -0.04 | -0.04 | -0.00 | -0.04 | -0.03 | -0.06 | -0.05 | 0.01 | 0.04 | -0.02 | 0.06 | 0.01 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.69 | -7.94 | 0.69 | -7.94 | 1.00 | -0.05 |
| 2013 | 0.32 | 2.19 | -7.79 | 2.19 | -7.79 | 0.78 | -0.44 |
| 2014 | 0.22 | 0.64 | -8.02 | 0.64 | -8.02 | 1.58 | 1.03 |
| 2015 | 0.26 | 1.56 | -5.94 | 1.56 | -5.94 | -0.67 | -1.61 |
| 2016 | 0.31 | 0.77 | -6.73 | 0.77 | -6.73 | 1.45 | 0.31 |
| 2017 | 0.09 | 1.40 | -6.86 | 1.40 | -6.86 | -0.12 | -1.16 |
| 2018 | 0.05 | 1.25 | -6.83 | 1.25 | -6.83 | 1.43 | 0.47 |
| 2019 | 0.29 | 1.80 | -5.85 | 1.80 | -5.85 | -0.30 | -1.15 |
| 2020 | 0.06 | 0.85 | -4.46 | 0.85 | -4.46 | 0.00 | -0.73 |
| 2021 | 0.08 | -0.15 | -7.23 | -0.15 | -7.23 | -0.06 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.46% against 1.57%).
- Against the market: long side 1.11% a year (Sharpe 0.58), short side 0.45% (Sharpe 0.25; positive = its names lagged the market); long share 71%. Raw: long 8.99%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.85% | 0.67 | 0.67 |
| mid | 46% | 0.72% | 0.77 | 0.33 |
| high | -0% | -0.00% | -0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.081% | -5.2% | 1395 |
| ICPT@2012-10-11 | ICPT | 0.062% | 4.0% | 297 |
| SGMS@2004-01-02 | SGMS | 0.061% | 3.9% | 1782 |
| MAXR@2017-10-10 | MAXR | 0.052% | 3.3% | 524 |
| EPZM@2013-05-31 | EPZM | -0.051% | -3.2% | 1783 |
| SNTA@2007-02-06 | MDGL | 0.048% | 3.1% | 1113 |
| SA@2004-04-20 | SA | -0.047% | -3.0% | 2391 |
| TGTX@2013-05-30 | TGTX | 0.045% | 2.8% | 1239 |
| VVI@2004-01-02 | VVI | 0.043% | 2.7% | 2517 |
| VECO@2004-01-02 | VECO | -0.042% | -2.7% | 2164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00175 | 281.1% | 0.4918% | 3.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00202 | 193.5% | -0.3900% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00203 | 168.1% | 0.3414% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00165 | 171.6% | 0.2836% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00174 | 145.0% | 0.2528% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00183 | 112.4% | 0.2061% | 1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00168 | 119.6% | 0.2007% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00138 | 130.4% | -0.1803% | -1.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00171 | 103.9% | 0.1774% | 1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00201 | -87.3% | 0.1754% | 1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.16 | -1.36 |

## Trials

Trials in this window, every evaluation counted: **57,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
