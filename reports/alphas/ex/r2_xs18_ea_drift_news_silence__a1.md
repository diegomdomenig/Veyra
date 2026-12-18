# r2_xs18_ea_drift_news_silence__a1

Entry at a+1: S times 1 + SIL + 0.5 NOC with SIL = no non-LIST article in the return window of a nor known by 15:30 of a+1; decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -92% / 15% / 10% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.85 |
| IC t-stat (Newey-West, 10 lags) | 5.43 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 5.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.33 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.40 | 0.31 |
| residual Sharpe after momentum and reversal | 0.24 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.41 |
| rank IC x 100 | 0.44 | 0.51 |
| IC t-stat | 5.43 | 5.36 |
| P&L t-stat, gross, unsmoothed | 1.24 | 0.99 |
| Sharpe, gross, best-net half-life | 0.48 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.24** | 0.49 | 0.04 | 0.60 |
| unsmoothed (h0) | 0.40 | 0.14 | 0.45 | 0.03 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.17 | 0.05 | -0.04 | 0.07 | 0.69 | -0.07 | 0.46 | 0.11 | -0.42 | -0.41 | -0.23 | -0.29 | 0.54 | 0.73 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.40 | -1.27% | 2.18% | 17.3% |
| 2 | -0.21 | 0.36 | -0.61% | 1.41% | 11.2% |
| 5 | -0.05 | 0.38 | -0.13% | 0.96% | 7.6% |
| 10 | 0.10 | 0.42 | 0.27% | 0.66% | 5.2% |
| 20 | 0.20 | 0.46 | 0.57% | 0.48% | 3.8% |
| 40 | 0.26 | 0.47 | 0.74% | 0.37% | 3.0% |
| 60 | 0.28 | 0.48 | 0.81% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.42 | 0.42 | 0.42 | 0.43 | 0.44 | 0.44 | 0.42 | 0.41 | 0.40 | 0.40 | 0.43 | 0.40 | 0.37 | 0.37 | 0.34 | 0.35 | 0.33 | 0.32 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.42 | 0.11 | 1.21 | -0.19 | 0.42 | 0.11 |
| 2013 | 0.01 | -1.07 | -1.50 | -1.53 | -3.07 | -1.07 | -1.50 |
| 2014 | 0.41 | 1.60 | 1.14 | 0.27 | -1.33 | 1.60 | 1.14 |
| 2015 | 0.70 | 1.64 | 1.41 | 1.00 | 0.11 | 1.64 | 1.41 |
| 2016 | 0.23 | -1.35 | -1.55 | -1.80 | -2.75 | -1.35 | -1.55 |
| 2017 | 0.86 | 1.28 | 1.02 | 1.86 | 0.84 | 1.28 | 1.02 |
| 2018 | 0.76 | 1.59 | 1.32 | 1.15 | -0.12 | 1.59 | 1.32 |
| 2019 | 0.31 | -0.55 | -0.77 | 0.00 | -0.93 | -0.55 | -0.77 |
| 2020 | 0.25 | 0.84 | 0.72 | 0.50 | 0.07 | 0.84 | 0.72 |
| 2021 | 0.78 | 0.75 | 0.58 | 1.07 | 0.36 | 0.75 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -92% of the gross P&L (15% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.61% against 1.40%).
- Against the market: long side 1.34% a year (Sharpe 0.69), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 97%. Raw: long 9.21%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.35% | 0.34 | 0.31 |
| mid | 55% | 0.77% | 0.57 | 0.34 |
| high | 20% | 0.27% | 0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.115% | -8.2% | 2258 |
| DXCM@2005-04-14 | DXCM | 0.059% | 4.2% | 2431 |
| DVAX@2004-02-19 | DVAX | 0.058% | 4.2% | 990 |
| STRP@2013-08-01 |  | -0.057% | -4.1% | 557 |
| VEEV@2013-10-16 | VEEV | 0.050% | 3.6% | 1785 |
| EPAM@2012-02-08 | EPAM | 0.049% | 3.5% | 2049 |
| FTNT@2009-11-18 | FTNT | 0.046% | 3.3% | 2373 |
| HUBS@2014-10-09 | HUBS | 0.044% | 3.1% | 1548 |
| SGMS@2004-01-02 | SGMS | -0.043% | -3.1% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.043% | 3.1% | 923 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00253 | 134.8% | -0.3414% | -2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00163 | 151.2% | -0.2459% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00255 | 92.7% | -0.2361% | -1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00341 | 68.6% | -0.2343% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00212 | 103.9% | -0.2203% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2138% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00184 | 108.0% | -0.1992% | -1.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00282 | -69.4% | -0.1953% | -1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00230 | -84.5% | 0.1943% | 1.4% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00182 | 98.0% | 0.1782% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -66% of the gross P&L (19% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.31% against 1.16%).
- Against the market: long side 1.30% a year (Sharpe 0.57), short side -0.18% (Sharpe -0.09; positive = its names lagged the market); long share 116%. Raw: long 9.18%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.85% | 0.66 | 0.31 |
| mid | -9% | -0.10% | -0.07 | 0.33 |
| high | 36% | 0.41% | 0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.138% | -11.9% | 1296 |
| STRP@2013-08-01 | STRP | -0.111% | -9.6% | 347 |
| CVM@2004-01-02 | CVM | 0.089% | 7.7% | 313 |
| ACIA@2016-05-13 |  | 0.076% | 6.6% | 640 |
| KNDI@2008-03-18 | KNDI | -0.070% | -6.0% | 629 |
| APPY@2007-08-28 | RIOT | -0.070% | -6.0% | 201 |
| DBRN@2004-01-02 | ASNA | -0.068% | -5.9% | 788 |
| ADBE@2004-01-02 | ADBE | 0.068% | 5.9% | 1601 |
| QSC@2004-01-02 |  | 0.067% | 5.8% | 385 |
| ZS@2018-03-16 | ZS | -0.067% | -5.8% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02183 | 31.5% | 0.6867% | 5.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00443 | 151.2% | -0.6701% | -5.8% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02404 | 22.9% | 0.5514% | 4.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00663 | 72.5% | -0.4809% | -4.2% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02095 | 20.1% | 0.4200% | 3.6% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01446 | 28.1% | -0.4059% | -3.5% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02661 | 14.1% | -0.3741% | -3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00262 | 134.8% | -0.3528% | -3.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00359 | 98.0% | 0.3521% | 3.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00588 | 57.4% | -0.3375% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.37 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **26,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
