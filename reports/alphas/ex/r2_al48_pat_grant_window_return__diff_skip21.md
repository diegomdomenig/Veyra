# r2_al48_pat_grant_window_return__diff_skip21

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against the company's own non-grant Tuesdays over 26 weeks without the latest month.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.01 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 12% / 105% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / -1.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.08 | 0.11 |
| residual Sharpe after momentum and reversal | 0.10 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.03 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.43 | 0.75 |
| P&L t-stat, gross, unsmoothed | 0.25 | 0.34 |
| Sharpe, gross, best-net half-life | -0.09 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.08 | **0.10** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.08 | 0.10 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.05 | 0.02 | -0.01 | -0.04 | -0.14 | 0.05 | -0.11 | 0.03 | 0.06 | 0.08 | 0.04 | 0.08 | -0.06 | 0.03 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.08 | -1.03% | 0.91% | 7.2% |
| 2 | -0.49 | 0.07 | -0.80% | 0.66% | 5.2% |
| 5 | -0.46 | 0.01 | -0.76% | 0.53% | 4.2% |
| 10 | -0.45 | -0.03 | -0.75% | 0.45% | 3.6% |
| 20 | -0.46 | -0.08 | -0.78% | 0.40% | 3.2% |
| 40 | -0.43 | -0.08 | -0.75% | 0.36% | 2.9% |
| 60 | -0.43 | -0.09 | -0.75% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.03 | 0.03 | 0.02 | 0.04 | 0.03 | 0.04 | 0.04 | 0.01 | -0.02 | -0.04 | -0.05 | -0.05 | -0.04 | -0.05 | -0.05 | -0.04 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.33 | -0.43 | 0.33 | -0.43 | -0.10 | -0.46 |
| 2013 | 0.38 | 0.90 | 0.04 | 0.90 | 0.04 | -0.04 | -0.41 |
| 2014 | 0.11 | 1.46 | 0.61 | 1.46 | 0.61 | -0.34 | -0.72 |
| 2015 | -0.39 | -1.48 | -2.29 | -1.48 | -2.29 | -1.54 | -1.93 |
| 2016 | 0.23 | 1.12 | 0.39 | 1.12 | 0.39 | 2.06 | 1.70 |
| 2017 | 0.08 | -1.23 | -1.93 | -1.23 | -1.93 | -0.81 | -1.13 |
| 2018 | 0.32 | 0.93 | 0.31 | 0.93 | 0.31 | 0.08 | -0.26 |
| 2019 | 0.23 | 1.18 | 0.49 | 1.18 | 0.49 | 0.28 | -0.05 |
| 2020 | -0.61 | -1.15 | -1.78 | -1.15 | -1.78 | -0.38 | -0.68 |
| 2021 | -0.28 | -0.94 | -1.65 | -0.94 | -1.65 | -0.11 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.08

- Top 1% of name-days: -18% of the gross P&L (12% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against 0.13%).
- Against the market: long side 1.69% a year (Sharpe 0.69), short side -1.57% (Sharpe -0.63; positive = its names lagged the market); long share 1324%. Raw: long 9.55%, short -9.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 196% | 0.25% | 0.24 | 0.26 |
| mid | -45% | -0.06% | -0.05 | 0.32 |
| high | -52% | -0.07% | -0.07 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.101% | -78.4% | 1302 |
| TSLA@2010-06-29 | TSLA | 0.090% | 70.0% | 2517 |
| AVII@2004-01-02 | SRPT | 0.083% | 64.5% | 2328 |
| ARRY@2004-01-02 |  | -0.082% | -63.4% | 1023 |
| PTCT@2013-06-20 | PTCT | 0.073% | 56.7% | 1826 |
| CPS@2013-10-17 | CPS | 0.067% | 52.2% | 1428 |
| PTLA@2013-05-22 |  | 0.067% | 51.9% | 1446 |
| MGNX@2013-10-10 | MGNX | -0.066% | -51.2% | 1742 |
| EXAS@2004-01-02 | EXAS | 0.066% | 50.9% | 2511 |
| TEX@2004-01-02 | TEX | -0.062% | -48.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00206 | 230.9% | -0.4766% | -37.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00261 | 168.1% | -0.4383% | -34.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00158 | 193.5% | 0.3051% | 23.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00345 | 84.2% | 0.2904% | 22.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00226 | 120.1% | 0.2713% | 21.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00155 | 170.8% | 0.2647% | 20.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00195 | 130.0% | 0.2538% | 19.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2520% | 19.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00261 | 95.1% | -0.2485% | -19.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00123 | 199.7% | 0.2466% | 19.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.16 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **44,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
