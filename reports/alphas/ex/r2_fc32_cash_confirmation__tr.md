# r2_fc32_cash_confirmation__tr

e = clip(eps_sue, +-3) / 3 held 60 sessions from the release; from the quarter's 10-Q on e x (1 + conf), conf = sign(e) x c (the 10-Q confirms or cancels the drift position); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -162% / 11% / -10% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 2.44 |
| IC t-stat (Newey-West, 10 lags) | 7.26 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0070 / 7.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.37 |
| residual Sharpe after momentum and reversal | 0.30 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.41 |
| rank IC x 100 | 0.61 | 0.71 |
| IC t-stat | 7.26 | 7.00 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.13 |
| Sharpe, gross, best-net half-life | 0.19 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.16 |
| best-net half-life | 60 | 0 |
| style R² | 0.53 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.30** | 0.28 | -0.00 | 0.51 |
| unsmoothed (h0) | 0.47 | 0.30 | 0.28 | -0.00 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.19 | -0.03 | 0.02 | -0.01 | -0.07 | 0.61 | -0.01 | 0.21 | 0.21 | -0.23 | -0.27 | 0.03 | -0.13 | 0.33 | 0.53 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.47 | -0.35% | 0.94% | 7.4% |
| 2 | -0.33 | 0.18 | -0.57% | 0.65% | 5.1% |
| 5 | -0.34 | 0.09 | -0.61% | 0.52% | 4.1% |
| 10 | -0.31 | 0.08 | -0.55% | 0.44% | 3.5% |
| 20 | -0.23 | 0.12 | -0.42% | 0.38% | 3.0% |
| 40 | -0.15 | 0.16 | -0.29% | 0.34% | 2.7% |
| 60 | -0.12 | 0.19 | -0.22% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.53 | 0.49 | 0.48 | 0.44 | 0.45 | 0.45 | 0.44 | 0.42 | 0.40 | 0.41 | 0.40 | 0.40 | 0.38 | 0.38 | 0.38 | 0.37 | 0.36 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 1.67 | 0.76 | 1.67 | 0.76 | 0.75 | 0.40 |
| 2013 | 0.59 | 0.44 | -0.68 | 0.44 | -0.68 | -0.81 | -1.28 |
| 2014 | 0.61 | 1.10 | -0.13 | 1.10 | -0.13 | 1.21 | 0.69 |
| 2015 | 1.35 | 2.06 | 1.35 | 2.06 | 1.35 | 1.36 | 1.06 |
| 2016 | 0.60 | -0.12 | -0.91 | -0.12 | -0.91 | -0.82 | -1.12 |
| 2017 | 1.26 | 2.62 | 1.75 | 2.62 | 1.75 | 0.51 | 0.18 |
| 2018 | 0.31 | 0.16 | -0.84 | 0.16 | -0.84 | -0.12 | -0.49 |
| 2019 | -0.24 | -1.45 | -2.26 | -1.45 | -2.26 | -1.43 | -1.79 |
| 2020 | 0.02 | -1.19 | -1.54 | -1.19 | -1.54 | -0.54 | -0.75 |
| 2021 | 0.90 | 2.28 | 1.64 | 2.28 | 1.64 | 2.05 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -162% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.85% against 0.84%).
- Against the market: long side 1.05% a year (Sharpe 0.94), short side -0.23% (Sharpe -0.22; positive = its names lagged the market); long share 127%. Raw: long 8.92%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.40% | 0.51 | 0.31 |
| mid | 16% | 0.13% | 0.16 | 0.33 |
| high | 36% | 0.30% | 0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.049% | -5.8% | 882 |
| W@2014-10-02 | W | -0.040% | -4.8% | 1413 |
| WTW@2004-01-02 | WW | 0.036% | 4.3% | 2189 |
| AA@2016-11-01 | AA | 0.033% | 3.9% | 890 |
| ATW@2004-01-02 |  | -0.032% | -3.8% | 1376 |
| MSTR@2004-01-02 | MSTR | -0.031% | -3.6% | 2321 |
| UNFI@2004-01-02 | UNFI | 0.030% | 3.6% | 1057 |
| GPRO@2014-06-26 | GPRO | -0.030% | -3.6% | 1157 |
| ABFS@2004-01-02 | ARCB | 0.029% | 3.5% | 2382 |
| STRP@2013-08-01 |  | -0.028% | -3.4% | 508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00136 | 199.7% | 0.2711% | 3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00068 | 295.4% | -0.2011% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00073 | 193.5% | 0.1414% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1409% | -1.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00151 | 92.5% | 0.1394% | 1.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00116 | 112.2% | -0.1297% | -1.6% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00538 | 23.8% | 0.1282% | 1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00154 | 83.0% | -0.1277% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00044 | 281.1% | 0.1250% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1209% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.51 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **78,857**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
