# r2_ps18_lowvol_move_rev__mirror_bot_steep

Steeper mirror clip(1 + 2 av, 0, 3), less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.23 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -2.24 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 17.2% |
| cost-model cost a year | 8.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.35% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.87 |
| residual Sharpe after momentum and reversal | 0.56 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.91 |
| rank IC x 100 | 0.09 | 0.14 |
| IC t-stat | 1.03 | 1.37 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.40 |
| Sharpe, gross, best-net half-life | 0.36 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.56** | -0.00 | 0.64 | 0.66 |
| unsmoothed (h0) | 0.96 | 0.56 | -0.00 | 0.64 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.01 | -0.11 | 0.05 | 0.23 | -0.38 | -0.52 | -0.11 | -0.30 | 0.19 | 0.28 | 0.18 | 0.20 | -0.05 | 0.53 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.23 | 0.96 | -6.54% | 9.11% | 72.3% |
| 2 | -1.06 | 0.77 | -3.43% | 5.68% | 45.0% |
| 5 | -0.66 | 0.63 | -2.18% | 4.00% | 31.7% |
| 10 | -0.42 | 0.55 | -1.39% | 2.96% | 23.5% |
| 20 | -0.36 | 0.36 | -1.20% | 2.17% | 17.2% |
| 40 | -0.44 | 0.09 | -1.55% | 1.61% | 12.8% |
| 60 | -0.50 | -0.06 | -1.85% | 1.38% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.03 | -0.09 | -0.18 | -0.19 | -0.04 | -0.17 | -0.19 | -0.15 | 0.01 | 0.20 | 0.16 | 0.07 | -0.02 | -0.04 | -0.01 | 0.05 | 0.01 | -0.11 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 4.66 | -1.25 | 4.66 | -1.25 | 1.51 | 0.46 |
| 2013 | 0.19 | 1.40 | -5.05 | 1.40 | -5.05 | -1.75 | -2.99 |
| 2014 | 0.06 | -0.17 | -4.81 | -0.17 | -4.81 | -0.95 | -1.78 |
| 2015 | 0.07 | 0.58 | -3.77 | 0.58 | -3.77 | -0.61 | -1.37 |
| 2016 | -0.33 | -0.50 | -5.09 | -0.50 | -5.09 | 0.29 | -0.66 |
| 2017 | 0.27 | 0.78 | -3.89 | 0.78 | -3.89 | 0.67 | -0.30 |
| 2018 | 0.22 | 1.88 | -3.00 | 1.88 | -3.00 | -0.27 | -1.21 |
| 2019 | -0.54 | -0.98 | -5.66 | -0.98 | -5.66 | 1.38 | 0.42 |
| 2020 | 0.37 | 2.19 | 0.76 | 2.19 | 0.76 | 1.11 | 0.75 |
| 2021 | -0.03 | 0.32 | -2.48 | 0.32 | -2.48 | 1.07 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.83% against 2.82%).
- Against the market: long side 1.55% a year (Sharpe 0.70), short side 1.28% (Sharpe 0.58; positive = its names lagged the market); long share 55%. Raw: long 9.43%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.72% | 0.88 | 0.66 |
| mid | 39% | 1.10% | 0.72 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.067% | -2.4% | 297 |
| COKE@2004-01-02 | COKE | -0.048% | -1.7% | 2517 |
| INSM@2004-01-02 | INSM | 0.046% | 1.6% | 1991 |
| XONE@2013-02-07 |  | -0.044% | -1.6% | 1114 |
| GCO@2004-01-02 | GCO | 0.042% | 1.5% | 2249 |
| KOP@2006-02-01 | KOP | 0.042% | 1.5% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.042% | 1.5% | 1490 |
| WNC@2004-01-02 | WNC | 0.041% | 1.5% | 2517 |
| KOS@2011-05-11 | KOS | -0.041% | -1.4% | 1825 |
| HYH@2014-11-03 | AVNS | 0.040% | 1.4% | 1551 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00162 | 281.1% | -0.4549% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00188 | 193.5% | 0.3640% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00144 | 230.9% | -0.3328% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00170 | 172.2% | 0.2935% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00182 | 145.0% | 0.2644% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00153 | 171.6% | 0.2627% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00208 | 119.6% | 0.2488% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00204 | 121.7% | 0.2484% | 0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00191 | 112.4% | -0.2150% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00125 | 168.1% | 0.2094% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.11 | -1.10 |

## Trials

Trials in this window, every evaluation counted: **19,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
