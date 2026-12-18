# r2_ps31_ats_signed_move__1530_bot

__1530_reg within the less liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.00 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -2.19 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 10.3% |
| cost-model cost a year | 4.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.24 | 1.19 |
| residual Sharpe after momentum and reversal | 1.23 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.18 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.75 | 1.22 |
| P&L t-stat, gross, unsmoothed | 3.88 | 3.82 |
| Sharpe, gross, best-net half-life | 0.56 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.24 | **1.23** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.24 | 1.23 | -0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | 0.20 | 0.02 | -0.05 | 0.15 | 0.28 | -0.13 | 0.12 | 0.10 | -0.17 | -0.09 | -0.19 | -0.07 | 0.17 | 0.17 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.00 | 1.24 | -8.88% | 10.83% | 86.0% |
| 2 | -2.36 | 1.08 | -4.42% | 6.20% | 49.2% |
| 5 | -1.53 | 0.88 | -2.87% | 4.26% | 33.8% |
| 10 | -1.14 | 0.71 | -2.06% | 3.10% | 24.6% |
| 20 | -0.79 | 0.60 | -1.40% | 2.21% | 17.5% |
| 40 | -0.46 | 0.56 | -0.82% | 1.57% | 12.5% |
| 60 | -0.29 | 0.56 | -0.53% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.02 | 0.01 | -0.01 | 0.04 | 0.02 | 0.02 | 0.01 | -0.01 | -0.04 | -0.02 | -0.01 | -0.09 | -0.07 | -0.05 | -0.10 | -0.08 | 0.02 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.10 | -7.86 | 1.10 | -7.86 | -1.32 | -2.30 |
| 2013 | 0.06 | 1.50 | -7.95 | 1.50 | -7.95 | 1.68 | 0.50 |
| 2014 | 0.00 | 0.58 | -7.49 | 0.58 | -7.49 | 0.52 | -0.55 |
| 2015 | 0.26 | 1.31 | -5.42 | 1.31 | -5.42 | -0.36 | -1.27 |
| 2016 | -0.05 | 0.93 | -5.49 | 0.93 | -5.49 | 1.49 | 0.58 |
| 2017 | 0.31 | 2.92 | -4.03 | 2.92 | -4.03 | 0.99 | -0.00 |
| 2018 | 0.07 | 2.55 | -4.70 | 2.55 | -4.70 | 0.09 | -0.79 |
| 2019 | -0.08 | -0.11 | -6.71 | -0.11 | -6.71 | 0.31 | -0.61 |
| 2020 | -0.14 | -0.08 | -3.74 | -0.08 | -3.74 | 0.45 | -0.12 |
| 2021 | 0.35 | 3.21 | -2.42 | 3.21 | -2.42 | 1.80 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.24

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.01% against 2.21%).
- Against the market: long side 1.24% a year (Sharpe 0.62), short side 0.97% (Sharpe 0.51; positive = its names lagged the market); long share 56%. Raw: long 9.12%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.69% | 1.13 | 0.67 |
| mid | 23% | 0.52% | 0.54 | 0.33 |
| high | 0% | 0.00% | 0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GTT@2013-06-17 | GTT | 0.067% | 3.0% | 783 |
| UNT@2004-01-02 | UNT | -0.059% | -2.7% | 1929 |
| UIS@2004-01-02 | UIS | 0.055% | 2.5% | 2496 |
| INSM@2004-01-02 | INSM | 0.050% | 2.3% | 1956 |
| RETA@2016-05-26 | RETA | 0.049% | 2.2% | 387 |
| CHEF@2011-07-28 | CHEF | -0.049% | -2.2% | 760 |
| LZB@2004-01-02 | LZB | -0.047% | -2.2% | 2517 |
| CPS@2013-10-17 | CPS | 0.047% | 2.1% | 1386 |
| VRNT@2004-01-02 | VRNT | -0.046% | -2.1% | 2242 |
| LCI@2004-01-02 | LCI | 0.045% | 2.1% | 1040 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00316 | 146.0% | 0.4611% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00215 | 193.5% | -0.4166% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00197 | 151.2% | 0.2982% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00147 | 168.1% | -0.2474% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2290% | -1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00203 | 109.7% | 0.2223% | 1.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00258 | 85.2% | 0.2197% | 1.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00263 | 83.0% | -0.2185% | -1.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00213 | 95.9% | -0.2041% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00154 | 130.4% | 0.2011% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.01 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **28,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
