# r2_xs19_ea_drift_short_response__flip_k1

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; S (1 - conf) (plateau of __flip's weight).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 15% / 13% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 3.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 3.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.13 |
| residual Sharpe after momentum and reversal | 0.36 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.41 |
| rank IC x 100 | 0.28 | 0.37 |
| IC t-stat | 3.82 | 4.24 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.42 |
| Sharpe, gross, best-net half-life | 0.56 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.36** | 0.49 | 0.04 | 0.60 |
| unsmoothed (h0) | 0.25 | -0.03 | 0.45 | 0.04 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.19 | 0.05 | -0.05 | 0.07 | 0.69 | -0.07 | 0.48 | 0.09 | -0.42 | -0.41 | -0.24 | -0.30 | 0.53 | 0.73 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.25 | -2.27% | 2.82% | 22.4% |
| 2 | -0.30 | 0.35 | -0.93% | 1.78% | 14.1% |
| 5 | -0.07 | 0.42 | -0.20% | 1.18% | 9.4% |
| 10 | 0.13 | 0.49 | 0.36% | 0.76% | 6.1% |
| 20 | 0.26 | 0.54 | 0.73% | 0.53% | 4.2% |
| 40 | 0.33 | 0.56 | 0.93% | 0.40% | 3.2% |
| 60 | 0.35 | 0.56 | 1.00% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.32 | 0.33 | 0.34 | 0.34 | 0.31 | 0.33 | 0.31 | 0.33 | 0.31 | 0.30 | 0.29 | 0.28 | 0.30 | 0.28 | 0.27 | 0.25 | 0.26 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.68 | 0.37 | 0.60 | -0.74 | 0.68 | 0.37 |
| 2013 | -0.22 | -1.20 | -1.63 | -1.61 | -3.30 | -1.20 | -1.63 |
| 2014 | 0.15 | 1.96 | 1.50 | -0.15 | -1.75 | 1.96 | 1.50 |
| 2015 | 0.60 | 1.83 | 1.60 | 1.19 | 0.18 | 1.83 | 1.60 |
| 2016 | 0.16 | -1.45 | -1.67 | -1.92 | -3.08 | -1.45 | -1.67 |
| 2017 | 0.68 | 1.40 | 1.13 | 2.09 | 1.04 | 1.40 | 1.13 |
| 2018 | 0.58 | 1.65 | 1.37 | 1.26 | -0.13 | 1.65 | 1.37 |
| 2019 | 0.41 | -0.46 | -0.70 | -0.37 | -1.43 | -0.46 | -0.70 |
| 2020 | 0.07 | 0.94 | 0.81 | 0.29 | -0.21 | 0.94 | 0.81 |
| 2021 | 0.45 | 0.74 | 0.57 | 0.40 | -0.35 | 0.74 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -69% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.77% against 1.61%).
- Against the market: long side 1.56% a year (Sharpe 0.77), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 98%. Raw: long 9.43%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.49% | 0.49 | 0.30 |
| mid | 54% | 0.87% | 0.65 | 0.34 |
| high | 16% | 0.25% | 0.17 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.132% | -8.2% | 2256 |
| NVAX@2004-01-02 | NVAX | -0.074% | -4.6% | 916 |
| DXCM@2005-04-14 | DXCM | 0.059% | 3.7% | 2429 |
| DVAX@2004-02-19 | DVAX | 0.053% | 3.3% | 982 |
| SGRY@2015-10-01 | SGRY | 0.053% | 3.3% | 458 |
| SQ@2015-11-19 | SQ | 0.052% | 3.2% | 1171 |
| HUBS@2014-10-09 | HUBS | 0.050% | 3.1% | 1546 |
| VEEV@2013-10-16 | VEEV | 0.050% | 3.1% | 1783 |
| FTNT@2009-11-18 | FTNT | 0.050% | 3.1% | 2371 |
| EPAM@2012-02-08 | EPAM | 0.048% | 3.0% | 2047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00298 | 134.8% | -0.4020% | -2.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00300 | 92.7% | -0.2777% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00229 | 103.9% | -0.2384% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00149 | 151.2% | -0.2259% | -1.4% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00468 | 47.5% | 0.2221% | 1.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00256 | 85.3% | 0.2184% | 1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00211 | 98.0% | 0.2072% | 1.3% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00328 | 62.5% | -0.2052% | -1.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00294 | 67.9% | -0.1993% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00183 | 108.0% | -0.1972% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -61% of the gross P&L (22% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.96% against 0.80%).
- Against the market: long side 1.10% a year (Sharpe 0.39), short side -0.33% (Sharpe -0.13; positive = its names lagged the market); long share 142%. Raw: long 8.98%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.73% | 0.47 | 0.29 |
| mid | -6% | -0.05% | -0.03 | 0.33 |
| high | 15% | 0.12% | 0.06 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.250% | -31.2% | 976 |
| STRP@2013-08-01 | STRP | -0.169% | -21.1% | 200 |
| ADBE@2004-01-02 | ADBE | 0.108% | 13.5% | 1201 |
| ZS@2018-03-16 | ZS | -0.099% | -12.4% | 318 |
| AXSM@2015-11-19 | AXSM | -0.095% | -11.8% | 330 |
| SPWH@2014-04-17 | SPWH | 0.089% | 11.1% | 222 |
| FRED@2004-01-02 | FRED | 0.086% | 10.8% | 420 |
| RHAT@2004-01-02 |  | 0.083% | 10.3% | 921 |
| JOYG@2004-01-02 |  | 0.082% | 10.3% | 652 |
| UNFI@2004-01-02 | UNFI | 0.082% | 10.3% | 871 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00776 | 151.2% | -1.1732% | -14.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01090 | 72.5% | -0.7905% | -9.9% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02964 | 22.9% | 0.6797% | 8.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00675 | 92.7% | -0.6258% | -7.8% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04246 | 14.1% | -0.5969% | -7.4% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02532 | 20.1% | 0.5078% | 6.3% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.02009 | -24.1% | 0.4834% | 6.0% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02276 | 21.2% | -0.4829% | -6.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00472 | 98.0% | 0.4625% | 5.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.01864 | 24.8% | -0.4625% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.27 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **35,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
