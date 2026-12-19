# r2_fq66_value_remeasured_composite__xold_small

__xold outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 11% / -30% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.18 |
| residual Sharpe after momentum and reversal | 0.73 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.25 |
| rank IC x 100 | 0.03 | 0.07 |
| IC t-stat | 0.44 | 0.87 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.54 |
| Sharpe, gross, best-net half-life | 0.29 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.15 |
| best-net half-life | 5 | 5 |
| style R² | 0.33 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.73** | -0.24 | -0.07 | 0.21 |
| unsmoothed (h0) | 0.39 | 0.73 | -0.24 | -0.07 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.01 | -0.24 | 0.03 | 0.03 | -0.18 | -0.44 | 0.14 | -0.30 | -0.01 | 0.27 | 0.18 | 0.17 | 0.09 | -0.35 | 0.33 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.39 | -0.38% | 1.07% | 8.5% |
| 2 | -0.01 | 0.32 | -0.03% | 0.55% | 4.3% |
| 5 | 0.01 | 0.29 | 0.03% | 0.44% | 3.5% |
| 10 | 0.01 | 0.27 | 0.01% | 0.39% | 3.1% |
| 20 | -0.01 | 0.24 | -0.03% | 0.35% | 2.8% |
| 40 | -0.03 | 0.22 | -0.06% | 0.33% | 2.6% |
| 60 | -0.03 | 0.21 | -0.07% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.02 | 0.01 | 0.03 | 0.03 | 0.04 | 0.04 | 0.02 | -0.00 | 0.01 | 0.01 | -0.01 | 0.01 | 0.00 | 0.01 | -0.03 | -0.01 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | -0.28 | -0.98 | -0.28 | -0.98 | -0.55 | -0.91 |
| 2013 | 0.29 | 0.50 | -0.25 | 0.50 | -0.25 | 0.14 | -0.23 |
| 2014 | 0.06 | 1.00 | 0.23 | 1.00 | 0.23 | 0.76 | 0.37 |
| 2015 | 0.14 | 1.52 | 0.91 | 1.52 | 0.91 | 1.41 | 1.10 |
| 2016 | 0.38 | 1.73 | 1.20 | 1.73 | 1.20 | 1.45 | 1.18 |
| 2017 | -0.24 | 0.06 | -0.47 | 0.06 | -0.47 | -0.06 | -0.35 |
| 2018 | 0.23 | 1.03 | 0.47 | 1.03 | 0.47 | 0.78 | 0.48 |
| 2019 | -0.49 | -0.40 | -1.01 | -0.40 | -1.01 | -0.45 | -0.78 |
| 2020 | -0.44 | -0.67 | -1.06 | -0.67 | -1.06 | -0.58 | -0.78 |
| 2021 | 0.23 | 0.31 | -0.18 | 0.31 | -0.18 | 0.60 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.04% against 0.95%).
- Against the market: long side 1.14% a year (Sharpe 0.39), short side -0.19% (Sharpe -0.07; positive = its names lagged the market); long share 120%. Raw: long 9.02%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 1.04% | 0.58 | 0.65 |
| mid | -2% | -0.02% | -0.01 | 0.32 |
| high | -9% | -0.08% | -0.14 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.109% | 11.6% | 1221 |
| BOOT@2014-10-30 | BOOT | -0.104% | -11.0% | 1471 |
| SKYW@2004-01-02 | SKYW | -0.082% | -8.7% | 2262 |
| MED@2004-01-02 | MED | 0.077% | 8.1% | 2465 |
| BCEI@2011-12-15 |  | -0.075% | -7.9% | 1378 |
| ICPT@2012-10-11 | ICPT | -0.072% | -7.6% | 891 |
| GB@2004-01-02 | ITGR | -0.071% | -7.5% | 2438 |
| LE@2014-04-07 | LE | -0.067% | -7.1% | 1689 |
| MYGN@2004-01-02 | MYGN | 0.067% | 7.0% | 1728 |
| FN@2010-06-25 | FN | -0.066% | -7.0% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00227 | 193.5% | 0.4394% | 4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00254 | 171.6% | 0.4350% | 4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00181 | 230.9% | -0.4180% | -4.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4155% | -4.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00276 | 121.7% | -0.3352% | -3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00296 | 112.4% | -0.3329% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00210 | 146.0% | -0.3062% | -3.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00327 | 87.7% | 0.2864% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00157 | 168.1% | -0.2635% | -2.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00299 | 87.3% | -0.2611% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.07 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **79,389**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
