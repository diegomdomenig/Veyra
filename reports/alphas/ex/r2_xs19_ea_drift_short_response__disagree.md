# r2_xs19_ea_drift_short_response__disagree

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; releases with conf < 0 only (shorts acted against the surprise), S decayed over 30 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.54 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.71 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 21% / 6% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.37 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 4.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.51 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.51 | 0.47 |
| residual Sharpe after momentum and reversal | 0.54 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.53 |
| rank IC x 100 | 0.25 | 0.30 |
| IC t-stat | 4.37 | 4.64 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.39 |
| Sharpe, gross, best-net half-life | 0.69 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.70 | **0.54** | 0.42 | 0.05 | 0.49 |
| unsmoothed (h0) | 0.51 | 0.32 | 0.41 | 0.07 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.21 | 0.05 | -0.05 | 0.08 | 0.64 | -0.07 | 0.47 | 0.05 | -0.41 | -0.39 | -0.25 | -0.30 | 0.51 | 0.64 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.51 | -1.39% | 3.08% | 24.5% |
| 2 | -0.10 | 0.49 | -0.37% | 1.89% | 15.0% |
| 5 | 0.06 | 0.53 | 0.19% | 1.23% | 9.7% |
| 10 | 0.26 | 0.64 | 0.74% | 0.81% | 6.4% |
| 20 | 0.40 | 0.70 | 1.09% | 0.57% | 4.5% |
| 40 | 0.44 | 0.69 | 1.17% | 0.43% | 3.4% |
| 60 | 0.45 | 0.69 | 1.19% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.25 | 0.25 | 0.24 | 0.27 | 0.26 | 0.21 | 0.25 | 0.26 | 0.21 | 0.25 | 0.18 | 0.17 | 0.14 | 0.12 | 0.08 | 0.09 | 0.12 | 0.11 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.09 | 0.65 | 1.31 | 0.18 | 0.50 | 0.16 |
| 2013 | -0.02 | -1.49 | -2.04 | -0.91 | -2.43 | -1.87 | -2.31 |
| 2014 | 0.07 | 2.08 | 1.52 | -0.10 | -1.44 | 2.65 | 2.18 |
| 2015 | 0.45 | 1.87 | 1.56 | 1.70 | 0.75 | 1.71 | 1.45 |
| 2016 | 0.09 | -1.40 | -1.71 | -2.22 | -3.30 | -1.43 | -1.67 |
| 2017 | 0.62 | 2.76 | 2.37 | 3.55 | 2.48 | 2.07 | 1.77 |
| 2018 | 0.38 | 1.56 | 1.12 | 0.60 | -0.58 | 2.05 | 1.74 |
| 2019 | 0.34 | -0.69 | -1.00 | 0.28 | -0.62 | -0.53 | -0.79 |
| 2020 | 0.16 | 0.92 | 0.75 | 0.59 | 0.05 | 1.28 | 1.13 |
| 2021 | 0.39 | 1.00 | 0.74 | 0.24 | -0.38 | 0.75 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.70

- Top 1% of name-days: -10% of the gross P&L (21% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.89% against 1.91%).
- Against the market: long side 1.52% a year (Sharpe 0.76), short side 0.37% (Sharpe 0.25; positive = its names lagged the market); long share 81%. Raw: long 9.40%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.69% | 0.60 | 0.30 |
| mid | 54% | 1.02% | 0.69 | 0.34 |
| high | 10% | 0.19% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.170% | -8.9% | 2171 |
| CLVS@2011-11-16 | CLVS | -0.064% | -3.4% | 1472 |
| FTNT@2009-11-18 | FTNT | 0.060% | 3.2% | 2371 |
| IMMU@2004-01-02 |  | 0.060% | 3.1% | 805 |
| DXCM@2005-04-14 | DXCM | 0.059% | 3.1% | 2429 |
| VEEV@2013-10-16 | VEEV | 0.055% | 2.9% | 1658 |
| FLGT@2016-09-29 | FLGT | 0.054% | 2.8% | 416 |
| DVAX@2004-02-19 | DVAX | 0.053% | 2.8% | 947 |
| PTCT@2013-06-20 | PTCT | 0.051% | 2.7% | 1675 |
| NMBL@2013-12-13 |  | -0.051% | -2.7% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00684 | 98.0% | 0.6705% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00456 | 134.8% | -0.6147% | -3.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00461 | 92.7% | -0.4275% | -2.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00458 | -84.5% | 0.3873% | 2.0% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00395 | -89.9% | 0.3553% | 1.9% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00382 | 85.3% | 0.3259% | 1.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00456 | -69.4% | -0.3162% | -1.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00445 | 67.9% | -0.3019% | -1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00260 | 114.4% | -0.2975% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2781% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 27% of the gross P&L (22% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.89% against 1.94%).
- Against the market: long side 1.32% a year (Sharpe 0.41), short side 0.62% (Sharpe 0.21; positive = its names lagged the market); long share 68%. Raw: long 9.19%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.66% | 0.31 | 0.29 |
| mid | 28% | 0.53% | 0.23 | 0.33 |
| high | 38% | 0.74% | 0.33 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FIZ@2004-01-02 | FIZZ | -0.275% | -14.2% | 161 |
| PRGS@2004-01-02 | PRGS | -0.211% | -10.9% | 750 |
| JOYG@2004-01-02 | JOY | 0.186% | 9.6% | 406 |
| FRED@2004-01-02 | FRED | 0.181% | 9.3% | 180 |
| CVM@2004-01-02 | CVM | -0.169% | -8.7% | 150 |
| RHAT@2004-01-02 | RHT | 0.167% | 8.6% | 360 |
| NMBL@2013-12-13 | NMBL | -0.166% | -8.6% | 120 |
| AXSM@2015-11-19 | AXSM | -0.155% | -8.0% | 90 |
| GME@2004-01-02 | GME | -0.149% | -7.7% | 573 |
| KMRT@2004-01-02 | SHLD | 0.139% | 7.2% | 419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.02740 | 72.5% | -1.9875% | -10.3% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.02804 | 40.2% | -1.1265% | -5.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01029 | 98.0% | 1.0086% | 5.2% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.03930 | 24.8% | -0.9750% | -5.0% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01884 | 42.6% | 0.8027% | 4.1% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.03351 | -22.8% | 0.7642% | 3.9% |  |
| 2012-06-29 | RHAT@2004-01-02 | RHT | 0.10383 | 7.2% | 0.7490% | 3.9% |  |
| 2012-07-13 | RHAT@2004-01-02 | RHT | 0.18232 | 4.0% | 0.7223% | 3.7% |  |
| 2012-07-06 | RHAT@2004-01-02 | RHT | 0.10905 | -6.6% | -0.7178% | -3.7% |  |
| 2018-10-12 | SGH@2017-05-24 | SGH | 0.08382 | 8.2% | 0.6844% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.15 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **34,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
