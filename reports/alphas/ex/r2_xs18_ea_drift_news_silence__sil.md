# r2_xs18_ea_drift_news_silence__sil

SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, release-dated) from two sessions after the release, times 1 + SIL (no consensus term); decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -98% / 15% / 10% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 5.16 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 4.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.30 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.25 | 0.21 |
| residual Sharpe after momentum and reversal | 0.22 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.38 |
| rank IC x 100 | 0.42 | 0.50 |
| IC t-stat | 5.16 | 5.15 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.68 |
| Sharpe, gross, best-net half-life | 0.47 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.22** | 0.50 | 0.04 | 0.60 |
| unsmoothed (h0) | 0.25 | -0.07 | 0.46 | 0.03 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.18 | 0.04 | -0.05 | 0.07 | 0.69 | -0.07 | 0.47 | 0.11 | -0.42 | -0.41 | -0.23 | -0.29 | 0.54 | 0.73 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.25 | -1.69% | 2.18% | 17.3% |
| 2 | -0.27 | 0.30 | -0.78% | 1.40% | 11.1% |
| 5 | -0.08 | 0.35 | -0.22% | 0.96% | 7.6% |
| 10 | 0.07 | 0.40 | 0.21% | 0.66% | 5.2% |
| 20 | 0.18 | 0.44 | 0.52% | 0.48% | 3.8% |
| 40 | 0.24 | 0.46 | 0.70% | 0.37% | 3.0% |
| 60 | 0.27 | 0.47 | 0.77% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.42 | 0.43 | 0.42 | 0.43 | 0.43 | 0.41 | 0.40 | 0.41 | 0.40 | 0.42 | 0.40 | 0.38 | 0.38 | 0.35 | 0.35 | 0.34 | 0.31 | 0.32 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.38 | 0.07 | 1.14 | -0.25 | 0.38 | 0.07 |
| 2013 | -0.09 | -1.07 | -1.49 | -1.52 | -3.00 | -1.07 | -1.49 |
| 2014 | 0.39 | 1.61 | 1.15 | 0.21 | -1.41 | 1.61 | 1.15 |
| 2015 | 0.77 | 1.60 | 1.37 | 1.28 | 0.37 | 1.60 | 1.37 |
| 2016 | 0.23 | -1.42 | -1.63 | -1.91 | -2.85 | -1.42 | -1.63 |
| 2017 | 0.83 | 1.23 | 0.96 | 1.92 | 0.87 | 1.23 | 0.96 |
| 2018 | 0.65 | 1.56 | 1.29 | 0.71 | -0.50 | 1.56 | 1.29 |
| 2019 | 0.31 | -0.56 | -0.79 | -0.01 | -0.94 | -0.56 | -0.79 |
| 2020 | 0.25 | 0.88 | 0.76 | 0.19 | -0.22 | 0.88 | 0.76 |
| 2021 | 0.74 | 0.75 | 0.57 | 0.59 | -0.14 | 0.75 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: -98% of the gross P&L (15% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.56% against 1.36%).
- Against the market: long side 1.32% a year (Sharpe 0.68), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 9.19%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.31% | 0.30 | 0.31 |
| mid | 57% | 0.77% | 0.58 | 0.34 |
| high | 20% | 0.27% | 0.18 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.116% | -8.6% | 2257 |
| DXCM@2005-04-14 | DXCM | 0.059% | 4.3% | 2430 |
| DVAX@2004-02-19 | DVAX | 0.057% | 4.2% | 986 |
| VEEV@2013-10-16 | VEEV | 0.050% | 3.7% | 1784 |
| EPAM@2012-02-08 | EPAM | 0.050% | 3.7% | 2048 |
| STRP@2013-08-01 |  | -0.050% | -3.7% | 556 |
| HUBS@2014-10-09 | HUBS | 0.045% | 3.3% | 1547 |
| FTNT@2009-11-18 | FTNT | 0.045% | 3.3% | 2372 |
| SGMS@2004-01-02 | SGMS | -0.044% | -3.2% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.044% | 3.2% | 922 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00257 | 134.8% | -0.3468% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00258 | 92.7% | -0.2396% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00153 | 151.2% | -0.2318% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00219 | 103.9% | -0.2280% | -1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00186 | 108.0% | -0.2006% | -1.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00285 | -69.4% | -0.1980% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00228 | -84.5% | 0.1928% | 1.4% | yes |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00264 | 68.6% | -0.1811% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00178 | 98.0% | 0.1742% | 1.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00256 | 67.9% | -0.1737% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -139% of the gross P&L (19% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.93% against 0.73%).
- Against the market: long side 1.23% a year (Sharpe 0.53), short side -0.53% (Sharpe -0.26; positive = its names lagged the market); long share 176%. Raw: long 9.11%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.59% | 0.47 | 0.31 |
| mid | -8% | -0.06% | -0.04 | 0.33 |
| high | 28% | 0.21% | 0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.160% | -21.8% | 1294 |
| STRP@2013-08-01 | STRP | -0.108% | -14.7% | 347 |
| CVM@2004-01-02 | CVM | 0.093% | 12.7% | 312 |
| KNDI@2008-03-18 | KNDI | -0.069% | -9.5% | 626 |
| ADBE@2004-01-02 | ADBE | 0.065% | 8.9% | 1601 |
| DBRN@2004-01-02 | ASNA | -0.065% | -8.8% | 786 |
| BBBY@2004-01-02 | BBBY | -0.060% | -8.2% | 1408 |
| APPY@2007-08-28 | RIOT | -0.060% | -8.2% | 199 |
| ZS@2018-03-16 | ZS | -0.059% | -8.1% | 419 |
| URBN@2004-01-02 | URBN | -0.059% | -8.1% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00421 | 151.2% | -0.6373% | -8.7% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01947 | 22.9% | 0.4465% | 6.1% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02803 | 14.1% | -0.3940% | -5.4% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.01963 | 20.1% | 0.3936% | 5.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00400 | 92.7% | -0.3711% | -5.1% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01269 | 28.1% | -0.3561% | -4.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00359 | 98.0% | 0.3515% | 4.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00260 | 134.8% | -0.3508% | -4.8% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00602 | 57.4% | -0.3455% | -4.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00283 | 121.7% | -0.3438% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.36 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **26,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
