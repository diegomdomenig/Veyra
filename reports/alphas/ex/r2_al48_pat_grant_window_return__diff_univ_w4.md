# r2_al48_pat_grant_window_return__diff_univ_w4

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over the latest 4 weeks; the whole universe as the zero-score control group.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.02 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 157% / 23% / 80% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.52 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / -1.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.11 |
| residual Sharpe after momentum and reversal | 0.16 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.03 |
| rank IC x 100 | -0.04 | -0.01 |
| IC t-stat | -0.45 | -0.12 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.37 |
| Sharpe, gross, best-net half-life | -0.16 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.16** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.13 | 0.16 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.10 | -0.01 | 0.03 | -0.00 | -0.15 | -0.02 | -0.08 | -0.03 | 0.06 | 0.07 | 0.07 | 0.08 | -0.06 | 0.04 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | 0.13 | -2.63% | 2.59% | 20.6% |
| 2 | -1.37 | -0.08 | -2.34% | 1.95% | 15.5% |
| 5 | -1.24 | -0.21 | -2.08% | 1.48% | 11.8% |
| 10 | -1.13 | -0.26 | -1.85% | 1.18% | 9.3% |
| 20 | -1.01 | -0.29 | -1.62% | 0.91% | 7.2% |
| 40 | -0.78 | -0.20 | -1.27% | 0.70% | 5.6% |
| 60 | -0.67 | -0.16 | -1.14% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.08 | -0.12 | -0.21 | -0.16 | -0.10 | -0.06 | -0.01 | -0.01 | 0.06 | 0.03 | 0.02 | 0.02 | -0.02 | -0.09 | -0.10 | -0.10 | -0.08 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.88 | -2.65 | -0.88 | -2.65 | -1.19 | -1.77 |
| 2013 | 0.39 | 1.86 | -0.24 | 1.86 | -0.24 | 2.30 | 1.76 |
| 2014 | -0.08 | 0.62 | -1.27 | 0.62 | -1.27 | 0.25 | -0.29 |
| 2015 | -0.32 | 0.38 | -1.21 | 0.38 | -1.21 | -1.24 | -1.74 |
| 2016 | -0.01 | -0.44 | -2.14 | -0.44 | -2.14 | 0.47 | -0.10 |
| 2017 | -0.03 | -0.01 | -1.91 | -0.01 | -1.91 | -1.56 | -2.13 |
| 2018 | -0.00 | -0.79 | -2.43 | -0.79 | -2.43 | 0.42 | -0.04 |
| 2019 | -0.18 | -0.56 | -2.14 | -0.56 | -2.14 | 0.52 | 0.03 |
| 2020 | 0.04 | 0.66 | -0.63 | 0.66 | -0.63 | -1.53 | -1.98 |
| 2021 | -0.21 | 0.53 | -0.94 | 0.53 | -0.94 | 0.16 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 157% of the gross P&L (23% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against 0.22%).
- Against the market: long side 1.43% a year (Sharpe 0.66), short side -1.20% (Sharpe -0.57; positive = its names lagged the market); long share 641%. Raw: long 9.29%, short -9.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.08% | -0.07 | 0.27 |
| mid | 12% | 0.03% | 0.02 | 0.33 |
| high | 123% | 0.26% | 0.27 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.094% | 43.8% | 2434 |
| AVII@2004-01-02 | SRPT | 0.086% | 40.1% | 2328 |
| AXSM@2015-11-19 | AXSM | -0.082% | -38.2% | 695 |
| MGNX@2013-10-10 | MGNX | 0.081% | 37.7% | 1742 |
| ARM@2004-01-02 | MTOR | -0.070% | -32.5% | 2289 |
| AQUA@2017-11-02 | AQUA | -0.068% | -31.7% | 796 |
| PBYI@2012-10-19 | PBYI | 0.068% | 31.4% | 1951 |
| W@2014-10-02 | W | 0.065% | 30.3% | 1574 |
| SGMS@2004-01-02 | SGMS | -0.063% | -29.2% | 2517 |
| ARNA@2004-01-02 | ARNA | 0.062% | 28.7% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00252 | 295.4% | 0.7457% | 34.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00246 | 230.9% | 0.5672% | 26.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00262 | 145.0% | 0.3802% | 17.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00207 | 170.8% | 0.3527% | 16.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00236 | 130.0% | 0.3064% | 14.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00249 | 119.6% | 0.2973% | 13.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00268 | 97.6% | 0.2616% | 12.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00263 | 95.9% | 0.2527% | 11.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00285 | 84.2% | 0.2403% | 11.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00244 | 98.0% | 0.2393% | 11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.01 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **44,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
