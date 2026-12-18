# r2_al48_pat_grant_window_return__diff_univ

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 26 weeks; the whole universe as the zero-score control group.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 16% / 40% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / -1.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.40 |
| residual Sharpe after momentum and reversal | 0.41 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.34 |
| rank IC x 100 | 0.01 | 0.09 |
| IC t-stat | 0.10 | 1.38 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.28 |
| Sharpe, gross, best-net half-life | 0.21 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.11 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.41** | -0.04 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.36 | 0.41 | -0.04 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.09 | 0.03 | 0.00 | -0.05 | -0.15 | 0.04 | -0.11 | 0.02 | 0.06 | 0.09 | 0.07 | 0.11 | -0.06 | 0.04 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.36 | -0.57% | 0.80% | 6.3% |
| 2 | -0.35 | 0.33 | -0.46% | 0.64% | 5.0% |
| 5 | -0.29 | 0.28 | -0.39% | 0.51% | 4.0% |
| 10 | -0.25 | 0.27 | -0.33% | 0.44% | 3.5% |
| 20 | -0.23 | 0.24 | -0.32% | 0.39% | 3.1% |
| 40 | -0.23 | 0.21 | -0.31% | 0.35% | 2.8% |
| 60 | -0.25 | 0.16 | -0.36% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | -0.01 | -0.02 | -0.04 | -0.03 | -0.00 | -0.01 | -0.02 | -0.03 | -0.02 | -0.03 | -0.02 | 0.00 | -0.00 | 0.02 | 0.02 | 0.01 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | -0.57 | -1.46 | -0.57 | -1.46 | -0.17 | -0.63 |
| 2013 | 0.21 | 1.65 | 0.72 | 1.65 | 0.72 | 0.82 | 0.33 |
| 2014 | -0.23 | 2.47 | 1.58 | 2.47 | 1.58 | 0.62 | 0.15 |
| 2015 | -0.04 | -0.41 | -1.23 | -0.41 | -1.23 | -0.92 | -1.39 |
| 2016 | 0.18 | -0.03 | -0.93 | -0.03 | -0.93 | 1.73 | 1.25 |
| 2017 | -0.01 | -0.90 | -1.72 | -0.90 | -1.72 | -0.73 | -1.13 |
| 2018 | 0.10 | 0.42 | -0.32 | 0.42 | -0.32 | -0.24 | -0.66 |
| 2019 | -0.16 | 0.82 | 0.01 | 0.82 | 0.01 | 1.24 | 0.81 |
| 2020 | -0.13 | 0.08 | -0.59 | 0.08 | -0.59 | -0.28 | -0.69 |
| 2021 | -0.11 | 0.46 | -0.27 | 0.46 | -0.27 | 0.33 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 36% of the gross P&L (16% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.35% against 0.47%).
- Against the market: long side 1.41% a year (Sharpe 0.75), short side -0.93% (Sharpe -0.47; positive = its names lagged the market); long share 296%. Raw: long 9.27%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.25% | 0.30 | 0.28 |
| mid | 38% | 0.18% | 0.21 | 0.33 |
| high | 8% | 0.04% | 0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.062% | 13.1% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.061% | -12.9% | 2517 |
| MNK@2013-07-01 | MNK | -0.057% | -12.1% | 1302 |
| ICPT@2012-10-11 | ICPT | 0.051% | 10.7% | 2014 |
| BLUE@2013-06-19 | BLUE | 0.050% | 10.6% | 1868 |
| PRTA@2012-12-21 | PRTA | 0.050% | 10.5% | 1911 |
| AVII@2004-01-02 | SRPT | 0.049% | 10.4% | 2328 |
| ENDP@2004-01-02 | ENDP | 0.047% | 10.0% | 1948 |
| LPSN@2004-01-02 | LPSN | 0.046% | 9.8% | 2517 |
| ARRY@2004-01-02 |  | -0.045% | -9.6% | 1023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00136 | 295.4% | 0.4018% | 8.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00142 | 230.9% | -0.3283% | -6.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3157% | 6.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00128 | 199.7% | 0.2560% | 5.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00149 | 168.1% | -0.2498% | -5.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00136 | 170.8% | 0.2319% | 4.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00115 | 193.5% | 0.2223% | 4.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00159 | 130.4% | 0.2071% | 4.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00114 | 172.2% | 0.1970% | 4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1957% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.05 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **44,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
