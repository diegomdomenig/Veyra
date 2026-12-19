# r2_sh76_constraint_x_disagreement__to_ctrl

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); Control: -ln M_63(V / sh) alone (plain turnover, through t-1).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.01 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1819% / 12% / 157% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | -0.11 |
| residual Sharpe after momentum and reversal | 0.18 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.00 |
| rank IC x 100 | 0.02 | 0.51 |
| IC t-stat | 0.18 | 2.44 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.33 |
| Sharpe, gross, best-net half-life | 0.01 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.79 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.18** | -0.06 | -0.09 | 0.04 |
| unsmoothed (h0) | -0.09 | 0.05 | -0.08 | -0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.07 | -0.19 | -0.24 | 0.29 | -0.83 | -0.10 | 0.12 | -0.08 | 0.05 | 0.15 | 0.08 | 0.09 | 0.00 | -0.21 | 0.79 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.09 | -1.02% | 0.55% | 4.4% |
| 2 | -0.37 | -0.10 | -0.86% | 0.38% | 3.0% |
| 5 | -0.34 | -0.09 | -0.79% | 0.34% | 2.7% |
| 10 | -0.32 | -0.08 | -0.75% | 0.31% | 2.5% |
| 20 | -0.28 | -0.04 | -0.64% | 0.29% | 2.3% |
| 40 | -0.24 | -0.01 | -0.55% | 0.28% | 2.3% |
| 60 | -0.22 | 0.01 | -0.50% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.02 | 0.03 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.01 | -0.22 | 0.13 | -0.22 | 0.01 | -0.22 |
| 2013 | 0.18 | -0.01 | -0.28 | 0.10 | -0.28 | -0.01 | -0.28 |
| 2014 | -0.40 | 0.10 | -0.17 | 0.09 | -0.32 | 0.10 | -0.17 |
| 2015 | 0.36 | 1.39 | 1.10 | 1.01 | 0.59 | 1.39 | 1.10 |
| 2016 | 0.49 | 1.37 | 1.09 | 1.41 | 1.01 | 1.37 | 1.09 |
| 2017 | -0.44 | -0.39 | -0.68 | -0.41 | -0.82 | -0.39 | -0.68 |
| 2018 | 0.15 | 0.61 | 0.33 | 0.38 | -0.02 | 0.61 | 0.33 |
| 2019 | 0.30 | 1.00 | 0.66 | 1.05 | 0.58 | 1.00 | 0.66 |
| 2020 | -0.89 | -1.76 | -1.92 | -1.97 | -2.19 | -1.76 | -1.92 |
| 2021 | 0.25 | 0.18 | -0.06 | -0.24 | -0.56 | 0.18 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: 1819% of the gross P&L (12% of the absolute contributions); top 10 names: 157%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against 0.03%).
- Against the market: long side 0.28% a year (Sharpe 0.20), short side -0.30% (Sharpe -0.28; positive = its names lagged the market); long share -1957%. Raw: long 8.16%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11606% | 3.72% | 0.76 | 0.37 |
| mid | -5753% | -1.84% | -0.77 | 0.30 |
| high | -5753% | -1.84% | -0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.064% | 201.1% | 2307 |
| GME@2004-01-02 | GME | 0.060% | 188.2% | 2285 |
| LOGI@2004-01-02 | LOGI | 0.048% | 150.3% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.044% | -138.4% | 2517 |
| PPC@2009-12-29 | PPC | 0.044% | 137.6% | 2493 |
| EDMC@2009-10-02 | EDMC | -0.043% | -134.0% | 147 |
| TTWO@2004-01-02 | TTWO | -0.040% | -123.8% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.039% | -121.1% | 2517 |
| LPX@2004-01-02 | LPX | -0.036% | -111.2% | 2517 |
| AAON@2004-01-02 | AAON | 0.035% | 108.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2402% | 75.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1847% | -57.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00131 | 103.9% | 0.1365% | 42.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00099 | 134.8% | 0.1334% | 41.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00158 | 81.1% | 0.1280% | 40.0% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00198 | 60.6% | 0.1202% | 37.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00172 | 68.7% | 0.1185% | 37.0% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00148 | 79.9% | 0.1184% | 37.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1180% | 36.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00093 | 121.7% | 0.1125% | 35.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: -108% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.19% against -0.22%).
- Against the market: long side 0.05% a year (Sharpe 0.03), short side -0.35% (Sharpe -0.31; positive = its names lagged the market); long share -16%. Raw: long 7.93%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1661% | 3.71% | 0.73 | 0.37 |
| mid | 836% | -1.87% | -0.80 | 0.30 |
| high | 925% | -2.07% | -0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.058% | -25.8% | 2274 |
| UBNT@2011-10-14 | UI | 0.050% | -22.5% | 2307 |
| LOGI@2004-01-02 | LOGI | 0.045% | -20.1% | 2431 |
| NVDA@2004-01-02 | NVDA | -0.044% | 19.8% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.042% | 18.7% | 2517 |
| EDMC@2009-10-02 | EDMC | -0.041% | 18.5% | 147 |
| PPC@2009-12-29 | PPC | 0.038% | -16.9% | 2493 |
| DPZ@2004-07-13 | DPZ | -0.036% | 16.2% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.035% | 15.9% | 2517 |
| CD@2004-01-02 | CAR | -0.035% | 15.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1837% | 8.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1690% | -7.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1418% | 6.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00100 | 134.8% | 0.1345% | -6.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00117 | 103.9% | 0.1219% | -5.5% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00194 | 60.6% | 0.1175% | -5.3% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00180 | -51.0% | -0.0920% | 4.1% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00176 | 52.1% | 0.0919% | -4.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00099 | 92.7% | 0.0918% | -4.1% |  |
| 2012-02-10 | CIE@2009-12-16 | CIE | 0.00280 | 32.6% | 0.0913% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.28 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **79,291**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
