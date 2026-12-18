# r2_xs18_ea_drift_news_silence__w3

As main with silence over the return windows of a-1 .. a+1.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 15% / 9% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 4.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 4.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.32 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.28 | 0.24 |
| residual Sharpe after momentum and reversal | 0.22 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.39 |
| rank IC x 100 | 0.40 | 0.50 |
| IC t-stat | 4.97 | 5.21 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.77 |
| Sharpe, gross, best-net half-life | 0.47 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.22** | 0.50 | 0.04 | 0.60 |
| unsmoothed (h0) | 0.28 | -0.03 | 0.46 | 0.03 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.17 | 0.04 | -0.05 | 0.07 | 0.69 | -0.07 | 0.46 | 0.11 | -0.42 | -0.41 | -0.23 | -0.29 | 0.54 | 0.73 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.28 | -1.61% | 2.18% | 17.3% |
| 2 | -0.24 | 0.32 | -0.72% | 1.41% | 11.2% |
| 5 | -0.06 | 0.37 | -0.17% | 0.96% | 7.6% |
| 10 | 0.09 | 0.41 | 0.24% | 0.66% | 5.2% |
| 20 | 0.19 | 0.44 | 0.54% | 0.48% | 3.8% |
| 40 | 0.25 | 0.46 | 0.71% | 0.37% | 3.0% |
| 60 | 0.27 | 0.47 | 0.78% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.43 | 0.43 | 0.43 | 0.43 | 0.41 | 0.41 | 0.41 | 0.40 | 0.43 | 0.40 | 0.38 | 0.37 | 0.34 | 0.35 | 0.34 | 0.32 | 0.33 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.40 | 0.10 | 1.34 | -0.06 | 0.40 | 0.10 |
| 2013 | -0.11 | -1.16 | -1.59 | -1.67 | -3.16 | -1.16 | -1.59 |
| 2014 | 0.37 | 1.68 | 1.23 | 0.45 | -1.13 | 1.68 | 1.23 |
| 2015 | 0.75 | 1.68 | 1.45 | 1.33 | 0.42 | 1.68 | 1.45 |
| 2016 | 0.20 | -1.41 | -1.61 | -1.95 | -2.88 | -1.41 | -1.61 |
| 2017 | 0.80 | 1.27 | 1.00 | 2.10 | 1.04 | 1.27 | 1.00 |
| 2018 | 0.63 | 1.53 | 1.26 | 0.82 | -0.40 | 1.53 | 1.26 |
| 2019 | 0.31 | -0.51 | -0.74 | -0.02 | -0.97 | -0.51 | -0.74 |
| 2020 | 0.23 | 0.83 | 0.70 | 0.16 | -0.24 | 0.83 | 0.70 |
| 2021 | 0.73 | 0.70 | 0.53 | 0.57 | -0.13 | 0.70 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: -95% of the gross P&L (15% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.57% against 1.37%).
- Against the market: long side 1.34% a year (Sharpe 0.68), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 9.21%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.34% | 0.33 | 0.31 |
| mid | 56% | 0.76% | 0.57 | 0.34 |
| high | 20% | 0.27% | 0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.117% | -8.5% | 2257 |
| DXCM@2005-04-14 | DXCM | 0.060% | 4.4% | 2430 |
| STRP@2013-08-01 |  | -0.057% | -4.2% | 556 |
| VEEV@2013-10-16 | VEEV | 0.051% | 3.7% | 1784 |
| NVAX@2004-01-02 | NVAX | -0.051% | -3.7% | 919 |
| EPAM@2012-02-08 | EPAM | 0.050% | 3.7% | 2048 |
| DVAX@2004-02-19 | DVAX | 0.048% | 3.5% | 986 |
| FTNT@2009-11-18 | FTNT | 0.046% | 3.4% | 2372 |
| HUBS@2014-10-09 | HUBS | 0.045% | 3.3% | 1547 |
| TRUP@2014-07-18 | TRUP | 0.044% | 3.2% | 922 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00257 | 134.8% | -0.3464% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00161 | 151.2% | -0.2431% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00258 | 92.7% | -0.2393% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00219 | 103.9% | -0.2274% | -1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00326 | 68.6% | -0.2236% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2184% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00185 | 108.0% | -0.1995% | -1.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00287 | -69.4% | -0.1993% | -1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00177 | 98.0% | 0.1738% | 1.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00256 | 67.9% | -0.1737% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -110% of the gross P&L (19% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.00% against 0.82%).
- Against the market: long side 1.27% a year (Sharpe 0.55), short side -0.49% (Sharpe -0.23; positive = its names lagged the market); long share 162%. Raw: long 9.15%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.64% | 0.50 | 0.31 |
| mid | -3% | -0.02% | -0.01 | 0.33 |
| high | 25% | 0.20% | 0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.166% | -20.2% | 1294 |
| CVM@2004-01-02 | CVM | 0.118% | 14.4% | 312 |
| STRP@2013-08-01 | STRP | -0.115% | -14.0% | 347 |
| DBRN@2004-01-02 | ASNA | -0.076% | -9.2% | 786 |
| URBN@2004-01-02 | URBN | -0.069% | -8.4% | 1580 |
| KNDI@2008-03-18 | KNDI | -0.066% | -8.1% | 626 |
| ADBE@2004-01-02 | ADBE | 0.065% | 7.9% | 1601 |
| QSC@2004-01-02 |  | 0.062% | 7.5% | 384 |
| BBBY@2004-01-02 | BBBY | -0.060% | -7.3% | 1408 |
| ZS@2018-03-16 | ZS | -0.059% | -7.2% | 419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00430 | 151.2% | -0.6497% | -7.9% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02669 | 22.9% | 0.6120% | 7.5% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02161 | 20.1% | 0.4334% | 5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00297 | 134.8% | -0.3999% | -4.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00429 | 92.7% | -0.3977% | -4.9% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02782 | 14.1% | -0.3912% | -4.8% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01387 | 28.1% | -0.3893% | -4.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00535 | 72.5% | -0.3880% | -4.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00360 | 98.0% | 0.3528% | 4.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00684 | 51.1% | -0.3494% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.34 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **26,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
