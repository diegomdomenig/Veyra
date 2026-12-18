# r2_xs19_ea_drift_short_response__flip

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; S (1 - 2 conf): the catalogue's weight with the sign the data show (the continuous form of __disagree).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.44 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.67 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 15% / 5% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.42 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.36 | 0.24 |
| residual Sharpe after momentum and reversal | 0.44 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.48 |
| rank IC x 100 | 0.27 | 0.33 |
| IC t-stat | 3.91 | 4.00 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.76 |
| Sharpe, gross, best-net half-life | 0.61 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.62 | **0.44** | 0.45 | 0.04 | 0.58 |
| unsmoothed (h0) | 0.36 | 0.12 | 0.42 | 0.04 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.20 | 0.05 | -0.05 | 0.07 | 0.68 | -0.08 | 0.48 | 0.07 | -0.42 | -0.41 | -0.24 | -0.30 | 0.53 | 0.71 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.36 | -1.92% | 2.82% | 22.3% |
| 2 | -0.25 | 0.42 | -0.75% | 1.77% | 14.1% |
| 5 | -0.03 | 0.48 | -0.08% | 1.18% | 9.3% |
| 10 | 0.18 | 0.56 | 0.48% | 0.76% | 6.1% |
| 20 | 0.32 | 0.61 | 0.84% | 0.53% | 4.2% |
| 40 | 0.37 | 0.62 | 1.01% | 0.41% | 3.2% |
| 60 | 0.39 | 0.61 | 1.06% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.26 | 0.26 | 0.27 | 0.27 | 0.24 | 0.26 | 0.26 | 0.25 | 0.25 | 0.22 | 0.22 | 0.23 | 0.23 | 0.22 | 0.21 | 0.17 | 0.22 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 1.02 | 0.66 | 0.71 | -0.61 | 0.90 | 0.57 |
| 2013 | -0.06 | -1.11 | -1.59 | -1.37 | -3.11 | -1.39 | -1.83 |
| 2014 | 0.12 | 2.01 | 1.49 | -0.37 | -1.91 | 2.06 | 1.59 |
| 2015 | 0.51 | 1.98 | 1.72 | 1.42 | 0.40 | 1.96 | 1.72 |
| 2016 | 0.19 | -1.50 | -1.75 | -1.95 | -3.14 | -1.52 | -1.74 |
| 2017 | 0.66 | 1.55 | 1.24 | 2.34 | 1.32 | 1.49 | 1.21 |
| 2018 | 0.62 | 1.46 | 1.13 | 1.37 | 0.03 | 1.65 | 1.35 |
| 2019 | 0.29 | -0.54 | -0.81 | -0.23 | -1.32 | -0.44 | -0.68 |
| 2020 | 0.11 | 0.93 | 0.78 | 0.41 | -0.13 | 1.06 | 0.92 |
| 2021 | 0.33 | 0.93 | 0.73 | 0.44 | -0.32 | 0.73 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.62

- Top 1% of name-days: -61% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.78% against 1.66%).
- Against the market: long side 1.53% a year (Sharpe 0.82), short side 0.12% (Sharpe 0.09; positive = its names lagged the market); long share 93%. Raw: long 9.40%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.60% | 0.61 | 0.30 |
| mid | 53% | 0.88% | 0.68 | 0.34 |
| high | 11% | 0.18% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.147% | -8.9% | 2256 |
| NVAX@2004-01-02 | NVAX | -0.069% | -4.2% | 916 |
| SQ@2015-11-19 | SQ | 0.061% | 3.7% | 1171 |
| SGRY@2015-10-01 | SGRY | 0.055% | 3.3% | 458 |
| STRP@2013-08-01 |  | -0.054% | -3.3% | 555 |
| DXCM@2005-04-14 | DXCM | 0.053% | 3.2% | 2429 |
| DVAX@2004-02-19 | DVAX | 0.047% | 2.8% | 982 |
| VEEV@2013-10-16 | VEEV | 0.047% | 2.8% | 1783 |
| FTNT@2009-11-18 | FTNT | 0.045% | 2.7% | 2371 |
| FIVN@2014-04-04 | FIVN | 0.045% | 2.7% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00349 | 134.8% | -0.4709% | -2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00351 | 92.7% | -0.3256% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00267 | 98.0% | 0.2612% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00171 | 151.2% | -0.2588% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00244 | 103.9% | -0.2532% | -1.5% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00528 | 47.5% | 0.2505% | 1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00274 | 85.3% | 0.2336% | 1.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00343 | 67.9% | -0.2326% | -1.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00338 | 62.5% | -0.2115% | -1.3% |  |
| 2020-04-08 | SGRY@2015-10-01 | SGRY | 0.00526 | 39.1% | 0.2057% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -16% of the gross P&L (23% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.26% against 1.15%).
- Against the market: long side 1.16% a year (Sharpe 0.42), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 9.04%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.98% | 0.61 | 0.29 |
| mid | 3% | 0.03% | 0.02 | 0.33 |
| high | 12% | 0.14% | 0.07 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.260% | -22.6% | 976 |
| STRP@2013-08-01 | STRP | -0.164% | -14.3% | 200 |
| FRED@2004-01-02 | FRED | 0.112% | 9.8% | 420 |
| AXSM@2015-11-19 | AXSM | -0.106% | -9.2% | 330 |
| JOYG@2004-01-02 |  | 0.099% | 8.6% | 652 |
| ADBE@2004-01-02 | ADBE | 0.097% | 8.5% | 1201 |
| ZS@2018-03-16 | ZS | -0.094% | -8.2% | 318 |
| CMTL@2004-01-02 | CMTL | -0.089% | -7.8% | 1200 |
| UNFI@2004-01-02 | UNFI | 0.087% | 7.6% | 871 |
| SPWH@2014-04-17 | SPWH | 0.086% | 7.5% | 222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00804 | 151.2% | -1.2152% | -10.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01055 | 72.5% | -0.7649% | -6.7% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.03070 | 22.9% | 0.7040% | 6.1% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.03925 | 14.1% | -0.5518% | -4.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02131 | 24.8% | -0.5289% | -4.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00554 | 92.7% | -0.5132% | -4.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00597 | -84.5% | 0.5048% | 4.4% | yes |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.01158 | 42.9% | -0.4970% | -4.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00493 | 98.0% | 0.4828% | 4.2% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01131 | 42.6% | 0.4818% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.21 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **35,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
