# r2_xs18_ea_drift_news_silence__nolist

As main with silence = no article of any kind (LIST articles count).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -97% / 15% / 9% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.74 |
| IC t-stat (Newey-West, 10 lags) | 5.15 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 4.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.32 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.30 | 0.26 |
| residual Sharpe after momentum and reversal | 0.24 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.41 |
| rank IC x 100 | 0.42 | 0.51 |
| IC t-stat | 5.15 | 5.33 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.84 |
| Sharpe, gross, best-net half-life | 0.48 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.24** | 0.49 | 0.04 | 0.60 |
| unsmoothed (h0) | 0.30 | -0.00 | 0.46 | 0.04 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.17 | 0.04 | -0.04 | 0.07 | 0.69 | -0.07 | 0.46 | 0.11 | -0.42 | -0.41 | -0.23 | -0.29 | 0.54 | 0.73 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.30 | -1.54% | 2.18% | 17.3% |
| 2 | -0.23 | 0.34 | -0.68% | 1.41% | 11.2% |
| 5 | -0.06 | 0.37 | -0.16% | 0.96% | 7.6% |
| 10 | 0.09 | 0.41 | 0.25% | 0.66% | 5.2% |
| 20 | 0.20 | 0.45 | 0.56% | 0.48% | 3.8% |
| 40 | 0.26 | 0.47 | 0.74% | 0.37% | 3.0% |
| 60 | 0.28 | 0.48 | 0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.43 | 0.43 | 0.43 | 0.44 | 0.44 | 0.42 | 0.41 | 0.41 | 0.40 | 0.43 | 0.40 | 0.38 | 0.38 | 0.34 | 0.35 | 0.34 | 0.32 | 0.33 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.41 | 0.10 | 1.42 | 0.01 | 0.41 | 0.10 |
| 2013 | -0.07 | -1.10 | -1.53 | -1.56 | -3.03 | -1.10 | -1.53 |
| 2014 | 0.36 | 1.65 | 1.20 | 0.49 | -1.09 | 1.65 | 1.20 |
| 2015 | 0.74 | 1.63 | 1.40 | 1.30 | 0.40 | 1.63 | 1.40 |
| 2016 | 0.26 | -1.34 | -1.54 | -1.82 | -2.76 | -1.34 | -1.54 |
| 2017 | 0.82 | 1.26 | 1.00 | 1.91 | 0.86 | 1.26 | 1.00 |
| 2018 | 0.66 | 1.61 | 1.34 | 0.88 | -0.35 | 1.61 | 1.34 |
| 2019 | 0.31 | -0.54 | -0.77 | -0.04 | -0.98 | -0.54 | -0.77 |
| 2020 | 0.21 | 0.85 | 0.73 | 0.24 | -0.17 | 0.85 | 0.73 |
| 2021 | 0.74 | 0.71 | 0.53 | 0.52 | -0.19 | 0.71 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -97% of the gross P&L (15% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.61% against 1.39%).
- Against the market: long side 1.34% a year (Sharpe 0.69), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 97%. Raw: long 9.21%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.33% | 0.32 | 0.31 |
| mid | 57% | 0.79% | 0.59 | 0.34 |
| high | 19% | 0.27% | 0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.115% | -8.3% | 2257 |
| DXCM@2005-04-14 | DXCM | 0.059% | 4.3% | 2430 |
| DVAX@2004-02-19 | DVAX | 0.058% | 4.2% | 986 |
| STRP@2013-08-01 |  | -0.055% | -4.0% | 556 |
| VEEV@2013-10-16 | VEEV | 0.051% | 3.6% | 1784 |
| NVAX@2004-01-02 | NVAX | -0.049% | -3.5% | 919 |
| EPAM@2012-02-08 | EPAM | 0.048% | 3.5% | 2048 |
| FTNT@2009-11-18 | FTNT | 0.046% | 3.3% | 2372 |
| HUBS@2014-10-09 | HUBS | 0.045% | 3.2% | 1547 |
| TRUP@2014-07-18 | TRUP | 0.044% | 3.1% | 922 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00253 | 134.8% | -0.3413% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00159 | 151.2% | -0.2409% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00254 | 92.7% | -0.2356% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00216 | 103.9% | -0.2248% | -1.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00326 | 68.6% | -0.2236% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2182% | -1.6% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00287 | -69.4% | -0.1990% | -1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00184 | 108.0% | -0.1990% | -1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00230 | -84.5% | 0.1943% | 1.4% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00177 | 98.0% | 0.1737% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -104% of the gross P&L (19% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.09% against 0.88%).
- Against the market: long side 1.33% a year (Sharpe 0.58), short side -0.49% (Sharpe -0.23; positive = its names lagged the market); long share 157%. Raw: long 9.21%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.68% | 0.53 | 0.31 |
| mid | -2% | -0.02% | -0.01 | 0.33 |
| high | 25% | 0.22% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.165% | -18.7% | 1294 |
| CVM@2004-01-02 | CVM | 0.119% | 13.5% | 312 |
| STRP@2013-08-01 | STRP | -0.111% | -12.6% | 347 |
| URBN@2004-01-02 | URBN | -0.074% | -8.3% | 1580 |
| KNDI@2008-03-18 | KNDI | -0.073% | -8.2% | 626 |
| DBRN@2004-01-02 | ASNA | -0.072% | -8.2% | 786 |
| ADBE@2004-01-02 | ADBE | 0.065% | 7.4% | 1601 |
| QSC@2004-01-02 |  | 0.063% | 7.1% | 384 |
| BBBY@2004-01-02 | BBBY | -0.060% | -6.8% | 1408 |
| PRGS@2004-01-02 | PRGS | -0.058% | -6.5% | 1600 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00428 | 151.2% | -0.6470% | -7.3% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02676 | 22.9% | 0.6137% | 6.9% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02179 | 20.1% | 0.4369% | 4.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00427 | 92.7% | -0.3962% | -4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00294 | 134.8% | -0.3961% | -4.5% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02757 | 14.1% | -0.3876% | -4.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00533 | 72.5% | -0.3867% | -4.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00360 | 98.0% | 0.3531% | 4.0% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00682 | 51.1% | -0.3485% | -3.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00283 | 121.7% | -0.3449% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.35 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **26,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
