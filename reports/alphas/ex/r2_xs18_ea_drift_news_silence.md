# r2_xs18_ea_drift_news_silence

SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, release-dated) from two sessions after the release, times 1 + SIL + 0.5 NOC (SIL: no non-LIST Benzinga article in the return windows of a and a+1; NOC: no Benzinga consensus), decayed over 40 sessions (catalogue (a)).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 15% / 10% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 5.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 4.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.32 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.28 | 0.25 |
| residual Sharpe after momentum and reversal | 0.24 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.40 |
| rank IC x 100 | 0.41 | 0.51 |
| IC t-stat | 5.12 | 5.29 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.79 |
| Sharpe, gross, best-net half-life | 0.48 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.24** | 0.49 | 0.04 | 0.60 |
| unsmoothed (h0) | 0.28 | -0.02 | 0.46 | 0.03 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.17 | 0.04 | -0.05 | 0.07 | 0.69 | -0.07 | 0.46 | 0.11 | -0.42 | -0.41 | -0.23 | -0.29 | 0.54 | 0.73 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.28 | -1.60% | 2.18% | 17.3% |
| 2 | -0.25 | 0.32 | -0.71% | 1.40% | 11.2% |
| 5 | -0.06 | 0.36 | -0.18% | 0.96% | 7.6% |
| 10 | 0.09 | 0.41 | 0.25% | 0.66% | 5.2% |
| 20 | 0.20 | 0.45 | 0.56% | 0.48% | 3.8% |
| 40 | 0.26 | 0.47 | 0.74% | 0.38% | 3.0% |
| 60 | 0.28 | 0.48 | 0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.42 | 0.43 | 0.43 | 0.44 | 0.44 | 0.42 | 0.41 | 0.41 | 0.40 | 0.43 | 0.40 | 0.37 | 0.37 | 0.34 | 0.35 | 0.34 | 0.31 | 0.33 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.41 | 0.10 | 1.38 | -0.02 | 0.41 | 0.10 |
| 2013 | -0.08 | -1.07 | -1.50 | -1.52 | -2.99 | -1.07 | -1.50 |
| 2014 | 0.34 | 1.62 | 1.16 | 0.35 | -1.24 | 1.62 | 1.16 |
| 2015 | 0.73 | 1.64 | 1.41 | 1.28 | 0.38 | 1.64 | 1.41 |
| 2016 | 0.25 | -1.35 | -1.56 | -1.85 | -2.79 | -1.35 | -1.56 |
| 2017 | 0.84 | 1.27 | 1.00 | 1.96 | 0.91 | 1.27 | 1.00 |
| 2018 | 0.65 | 1.58 | 1.31 | 0.79 | -0.43 | 1.58 | 1.31 |
| 2019 | 0.30 | -0.56 | -0.79 | -0.04 | -0.99 | -0.56 | -0.79 |
| 2020 | 0.22 | 0.86 | 0.74 | 0.24 | -0.17 | 0.86 | 0.74 |
| 2021 | 0.73 | 0.75 | 0.57 | 0.50 | -0.20 | 0.75 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -95% of the gross P&L (15% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.60% against 1.39%).
- Against the market: long side 1.33% a year (Sharpe 0.68), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 96%. Raw: long 9.19%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.34% | 0.33 | 0.31 |
| mid | 55% | 0.77% | 0.58 | 0.34 |
| high | 20% | 0.28% | 0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.115% | -8.2% | 2257 |
| DXCM@2005-04-14 | DXCM | 0.059% | 4.2% | 2430 |
| DVAX@2004-02-19 | DVAX | 0.057% | 4.1% | 986 |
| STRP@2013-08-01 |  | -0.055% | -4.0% | 556 |
| VEEV@2013-10-16 | VEEV | 0.050% | 3.6% | 1784 |
| EPAM@2012-02-08 | EPAM | 0.049% | 3.5% | 2048 |
| FTNT@2009-11-18 | FTNT | 0.046% | 3.3% | 2372 |
| HUBS@2014-10-09 | HUBS | 0.044% | 3.2% | 1547 |
| SGMS@2004-01-02 | SGMS | -0.043% | -3.1% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.043% | 3.1% | 922 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00253 | 134.8% | -0.3409% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00159 | 151.2% | -0.2398% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00254 | 92.7% | -0.2354% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00216 | 103.9% | -0.2248% | -1.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00322 | 68.6% | -0.2212% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2149% | -1.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00286 | -69.4% | -0.1982% | -1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00183 | 108.0% | -0.1979% | -1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00228 | -84.5% | 0.1930% | 1.4% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00177 | 98.0% | 0.1733% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -104% of the gross P&L (19% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.04% against 0.83%).
- Against the market: long side 1.29% a year (Sharpe 0.56), short side -0.49% (Sharpe -0.24; positive = its names lagged the market); long share 162%. Raw: long 9.16%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.66% | 0.52 | 0.31 |
| mid | -5% | -0.04% | -0.03 | 0.33 |
| high | 26% | 0.21% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.166% | -20.0% | 1294 |
| CVM@2004-01-02 | CVM | 0.118% | 14.2% | 312 |
| STRP@2013-08-01 | STRP | -0.111% | -13.3% | 347 |
| KNDI@2008-03-18 | KNDI | -0.075% | -9.0% | 626 |
| DBRN@2004-01-02 | ASNA | -0.071% | -8.6% | 786 |
| URBN@2004-01-02 | URBN | -0.071% | -8.5% | 1580 |
| ADBE@2004-01-02 | ADBE | 0.066% | 7.9% | 1601 |
| QSC@2004-01-02 |  | 0.061% | 7.4% | 384 |
| APPY@2007-08-28 | RIOT | -0.061% | -7.4% | 199 |
| BBBY@2004-01-02 | BBBY | -0.059% | -7.1% | 1408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00428 | 151.2% | -0.6471% | -7.8% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02656 | 22.9% | 0.6091% | 7.3% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02164 | 20.1% | 0.4339% | 5.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00427 | 92.7% | -0.3963% | -4.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00294 | 134.8% | -0.3961% | -4.8% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01403 | 28.1% | -0.3939% | -4.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00533 | 72.5% | -0.3867% | -4.7% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02749 | 14.1% | -0.3866% | -4.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00359 | 98.0% | 0.3514% | 4.2% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00682 | 51.1% | -0.3486% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.35 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **26,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
