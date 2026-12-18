# r2_ow1_skill_trade_follow__tb_h63

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, live 63 sessions.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 19% / 3% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.51 |
| residual Sharpe after momentum and reversal | 0.78 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.48 |
| rank IC x 100 | 0.17 | 0.13 |
| IC t-stat | 3.42 | 2.61 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.68 |
| Sharpe, gross, best-net half-life | 0.55 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.11 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.78** | -0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.70 | 0.78 | -0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00 | -0.06 | 0.05 | -0.02 | -0.02 | -0.03 | 0.11 | -0.03 | -0.00 | 0.00 | 0.01 | -0.00 | 0.00 | -0.06 | 0.02 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.70 | -0.10% | 0.97% | 7.7% |
| 2 | 0.02 | 0.61 | 0.03% | 0.70% | 5.6% |
| 5 | 0.03 | 0.55 | 0.04% | 0.59% | 4.7% |
| 10 | -0.04 | 0.44 | -0.06% | 0.52% | 4.1% |
| 20 | -0.12 | 0.33 | -0.19% | 0.46% | 3.7% |
| 40 | -0.13 | 0.29 | -0.20% | 0.41% | 3.2% |
| 60 | -0.06 | 0.34 | -0.10% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.17 | 0.18 | 0.16 | 0.17 | 0.16 | 0.15 | 0.14 | 0.14 | 0.12 | 0.11 | 0.10 | 0.10 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.14 | -1.08 | -0.14 | -1.08 | -0.06 | -0.70 |
| 2013 | 0.16 | 2.18 | 1.23 | 2.18 | 1.23 | 1.86 | 1.27 |
| 2014 | 0.34 | 2.15 | 1.25 | 2.15 | 1.25 | 1.88 | 1.27 |
| 2015 | 0.25 | -0.33 | -1.13 | -0.33 | -1.13 | -0.28 | -0.83 |
| 2016 | 0.25 | -0.19 | -0.98 | -0.19 | -0.98 | -0.25 | -0.80 |
| 2017 | -0.12 | -1.19 | -1.94 | -1.19 | -1.94 | -1.27 | -1.82 |
| 2018 | 0.18 | 1.34 | 0.51 | 1.34 | 0.51 | 0.98 | 0.40 |
| 2019 | 0.26 | 0.04 | -0.67 | 0.04 | -0.67 | -0.13 | -0.62 |
| 2020 | 0.19 | 2.07 | 1.48 | 2.07 | 1.48 | 1.72 | 1.30 |
| 2021 | 0.38 | 0.90 | 0.25 | 0.90 | 0.25 | 0.82 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 32% of the gross P&L (19% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.03% against 1.13%).
- Against the market: long side 0.44% a year (Sharpe 0.26), short side 0.67% (Sharpe 0.39; positive = its names lagged the market); long share 39%. Raw: long 8.29%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.08% | 0.07 | 0.34 |
| mid | 61% | 0.68% | 0.67 | 0.37 |
| high | 32% | 0.36% | 0.45 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.082% | 7.3% | 985 |
| SM@2004-01-02 | SM | 0.077% | 6.8% | 2307 |
| CSIQ@2006-11-09 | CSIQ | -0.066% | -5.9% | 2142 |
| GPRE@2006-03-15 | GPRE | -0.062% | -5.5% | 1869 |
| INSM@2004-01-02 | INSM | 0.055% | 4.9% | 2055 |
| PRTA@2012-12-21 | PRTA | -0.054% | -4.8% | 1911 |
| CD@2004-01-02 | CAR | 0.054% | 4.8% | 2517 |
| LJPC@2004-01-02 | LJPC | -0.052% | -4.6% | 652 |
| HIIQ@2013-02-08 |  | 0.049% | 4.3% | 754 |
| ZGNX@2010-11-23 | ZGNX | -0.049% | -4.3% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00261 | 172.2% | -0.4495% | -4.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00239 | 114.4% | 0.2737% | 2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00250 | 103.9% | 0.2601% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00197 | 130.4% | -0.2576% | -2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00224 | 112.4% | 0.2523% | 2.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00270 | 92.5% | -0.2501% | -2.2% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00315 | -74.4% | -0.2339% | -2.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00266 | 85.3% | 0.2268% | 2.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00244 | 92.8% | 0.2268% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2256% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.23 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **18,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
