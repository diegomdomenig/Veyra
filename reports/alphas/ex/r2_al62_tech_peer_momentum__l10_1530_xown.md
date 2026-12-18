# r2_al62_tech_peer_momentum__l10_1530_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 10 sessions ending at 15:30 of t, all peers, residual on the company's own sum over the same window.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.26% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.75 |
| residual Sharpe after momentum and reversal | 0.77 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.70 |
| rank IC x 100 | 0.15 | 0.14 |
| IC t-stat | 1.29 | 1.11 |
| P&L t-stat, gross, unsmoothed | 2.11 | 2.21 |
| Sharpe, gross, best-net half-life | 0.60 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.77** | 0.01 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.72 | 0.77 | 0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.10 | -0.03 | 0.05 | 0.00 | 0.22 | 0.02 | 0.11 | 0.01 | -0.13 | -0.12 | -0.16 | -0.14 | 0.12 | 0.08 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.72 | -3.96% | 5.44% | 43.1% |
| 2 | -0.97 | 0.30 | -2.29% | 2.75% | 21.8% |
| 5 | -0.64 | 0.29 | -1.56% | 2.02% | 16.0% |
| 10 | -0.33 | 0.39 | -0.83% | 1.56% | 12.4% |
| 20 | -0.03 | 0.52 | -0.09% | 1.19% | 9.5% |
| 40 | 0.18 | 0.61 | 0.49% | 0.92% | 7.3% |
| 60 | 0.22 | 0.60 | 0.62% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.02 | -0.07 | -0.06 | -0.06 | -0.08 | -0.06 | 0.02 | 0.07 | 0.11 | 0.06 | 0.03 | -0.01 | -0.08 | -0.11 | -0.13 | -0.09 | -0.04 | -0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 1.28 | -1.61 | 1.28 | -1.61 | 0.79 | 0.39 |
| 2013 | 0.34 | 1.52 | -1.68 | 1.52 | -1.68 | 2.67 | 2.21 |
| 2014 | 0.47 | 2.14 | -0.21 | 2.14 | -0.21 | 0.80 | 0.46 |
| 2015 | 0.23 | 1.64 | -0.85 | 1.64 | -0.85 | 1.00 | 0.68 |
| 2016 | -0.02 | 0.30 | -1.91 | 0.30 | -1.91 | -1.19 | -1.60 |
| 2017 | -0.16 | -0.86 | -3.53 | -0.86 | -3.53 | -0.37 | -0.80 |
| 2018 | -0.09 | 0.26 | -2.28 | 0.26 | -2.28 | 0.82 | 0.42 |
| 2019 | 0.19 | 0.99 | -1.23 | 0.99 | -1.23 | 0.32 | -0.12 |
| 2020 | 0.27 | 0.76 | -0.96 | 0.76 | -0.96 | 0.70 | 0.41 |
| 2021 | -0.13 | -0.68 | -3.13 | -0.68 | -3.13 | 0.78 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.54% against 1.72%).
- Against the market: long side 2.23% a year (Sharpe 0.81), short side -0.49% (Sharpe -0.19; positive = its names lagged the market); long share 128%. Raw: long 10.10%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.45% | 0.38 | 0.25 |
| mid | 49% | 0.84% | 0.61 | 0.30 |
| high | 25% | 0.43% | 0.36 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.125% | 7.2% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.087% | 5.0% | 2014 |
| SSYS@2004-01-02 | SSYS | -0.083% | -4.8% | 2517 |
| HTI@2004-11-01 | HALO | 0.077% | 4.5% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.077% | 4.5% | 1595 |
| WDC@2004-01-02 | WDC | 0.070% | 4.1% | 2517 |
| ABX@2004-01-02 | GOLD | 0.067% | 3.9% | 1425 |
| SZYM@2011-05-27 | SZYM | 0.066% | 3.8% | 523 |
| JUNO@2014-12-19 |  | -0.065% | -3.8% | 532 |
| PTLA@2013-05-22 |  | -0.065% | -3.8% | 1430 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00444 | 295.4% | 1.3128% | 7.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00241 | 281.1% | 0.6783% | 3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00344 | 168.1% | -0.5781% | -3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00284 | 193.5% | 0.5493% | 3.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00334 | 120.1% | 0.4006% | 2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00300 | 130.0% | -0.3904% | -2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00243 | 140.1% | 0.3412% | 2.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00382 | 87.3% | 0.3332% | 1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00178 | 172.2% | 0.3066% | 1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00162 | 170.8% | 0.2763% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.21 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **56,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
