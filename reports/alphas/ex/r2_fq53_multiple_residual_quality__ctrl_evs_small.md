# r2_fq53_multiple_residual_quality__ctrl_evs_small

Control: the plain multiple (__ctrl_evs) outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 13% / 28% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 5.4% |
| cost-model cost a year | 3.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.84% / -0.33% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.40 |
| residual Sharpe after momentum and reversal | 0.65 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.39 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 0.46 | 0.31 |
| P&L t-stat, gross, unsmoothed | 0.92 | 1.17 |
| Sharpe, gross, best-net half-life | 0.32 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.24 |
| best-net half-life | 0 | 0 |
| style R² | 0.69 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.65** | -0.59 | -0.00 | 0.32 |
| unsmoothed (h0) | 0.32 | 0.65 | -0.59 | -0.00 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.09 | -0.42 | 0.01 | 0.02 | -0.18 | -0.53 | 0.01 | -0.46 | 0.08 | 0.37 | 0.48 | 0.55 | 0.49 | -0.39 | 0.69 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.32 | 0.58% | 0.68% | 5.4% |
| 2 | 0.12 | 0.26 | 0.55% | 0.44% | 3.5% |
| 5 | 0.08 | 0.21 | 0.37% | 0.39% | 3.1% |
| 10 | 0.04 | 0.17 | 0.19% | 0.36% | 2.8% |
| 20 | 0.00 | 0.13 | 0.00% | 0.34% | 2.7% |
| 40 | -0.04 | 0.09 | -0.19% | 0.33% | 2.6% |
| 60 | -0.07 | 0.06 | -0.32% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.02 | 0.04 | 0.04 | 0.03 | 0.03 | 0.05 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | -0.00 | 0.00 | -0.01 | -0.00 | -0.01 | -0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.99 | 1.63 | 1.99 | 1.63 | 1.99 | 1.63 |
| 2013 | 0.45 | 0.92 | 0.57 | 0.92 | 0.57 | 0.92 | 0.57 |
| 2014 | 0.26 | 1.06 | 0.79 | 1.06 | 0.79 | 1.06 | 0.79 |
| 2015 | -0.34 | -0.43 | -0.61 | -0.43 | -0.61 | -0.43 | -0.61 |
| 2016 | 0.56 | 2.18 | 1.99 | 2.18 | 1.99 | 2.18 | 1.99 |
| 2017 | -0.33 | -1.22 | -1.44 | -1.22 | -1.44 | -1.22 | -1.44 |
| 2018 | -0.35 | -0.79 | -1.01 | -0.79 | -1.01 | -0.79 | -1.01 |
| 2019 | -0.12 | 0.23 | 0.05 | 0.23 | 0.05 | 0.23 | 0.05 |
| 2020 | -0.45 | -0.80 | -0.95 | -0.80 | -0.95 | -0.80 | -0.95 |
| 2021 | 0.47 | 1.35 | 1.18 | 1.35 | 1.18 | 1.35 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 28% of the gross P&L (13% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.53% against 1.51%).
- Against the market: long side 1.84% a year (Sharpe 0.51), short side -0.33% (Sharpe -0.09; positive = its names lagged the market); long share 122%. Raw: long 9.72%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.54% | 0.20 | 0.65 |
| mid | 31% | 0.48% | 0.20 | 0.32 |
| high | 33% | 0.49% | 0.62 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASF@2004-01-02 | NSP | 0.140% | 9.3% | 2021 |
| REGI@2012-01-19 | REGI | 0.133% | 8.8% | 2094 |
| STRP@2013-08-01 |  | -0.125% | -8.3% | 562 |
| FLGT@2016-09-29 | FLGT | -0.117% | -7.7% | 441 |
| HEES@2006-01-31 | HEES | 0.101% | 6.7% | 2412 |
| ADS@2004-01-02 | ADS | 0.101% | 6.7% | 270 |
| BLNK@2018-02-14 | BLNK | -0.100% | -6.6% | 333 |
| KBH@2004-01-02 | KBH | 0.097% | 6.4% | 2274 |
| SANM@2004-01-02 | SANM | 0.096% | 6.4% | 2090 |
| KFRC@2004-01-02 | KFRC | 0.093% | 6.2% | 2470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00475 | 168.1% | -0.7983% | -5.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00385 | 146.0% | -0.5615% | -3.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00525 | 87.7% | 0.4603% | 3.1% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01167 | 38.4% | -0.4484% | -3.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00516 | 83.0% | 0.4279% | 2.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00270 | 151.2% | -0.4076% | -2.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00443 | 88.3% | 0.3917% | 2.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00574 | 59.9% | 0.3437% | 2.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00386 | 84.4% | 0.3253% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00186 | 172.2% | -0.3208% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.14 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **68,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
