# r2_ea5_surp_rev_margin_split__ctrl_ea1

EA5 control: EA1's main (the EPS surprise over the firm's own surprise std, own scale only, held 63 sessions, inverse-volatility sizing) on EA5's releases.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.64 |
| IC t-stat (Newey-West, 10 lags) | 4.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | 0.57 |
| residual Sharpe after momentum and reversal | 0.47 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.59 |
| rank IC x 100 | 0.28 | 0.34 |
| IC t-stat | 4.35 | 4.59 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.75 |
| Sharpe, gross, best-net half-life | 0.57 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.47** | 0.13 | -0.01 | 0.23 |
| unsmoothed (h0) | 0.56 | 0.46 | 0.07 | 0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.01 | 0.01 | 0.02 | 0.01 | 0.41 | 0.01 | 0.17 | 0.12 | -0.24 | -0.21 | -0.10 | -0.16 | 0.18 | 0.22 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.56 | -0.36% | 0.72% | 5.7% |
| 2 | -0.34 | 0.37 | -0.35% | 0.52% | 4.1% |
| 5 | -0.33 | 0.30 | -0.35% | 0.45% | 3.6% |
| 10 | -0.27 | 0.32 | -0.29% | 0.42% | 3.3% |
| 20 | -0.12 | 0.41 | -0.14% | 0.38% | 3.0% |
| 40 | 0.05 | 0.52 | 0.06% | 0.34% | 2.7% |
| 60 | 0.12 | 0.57 | 0.15% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.26 | 0.26 | 0.24 | 0.23 | 0.24 | 0.25 | 0.23 | 0.23 | 0.22 | 0.24 | 0.24 | 0.23 | 0.24 | 0.24 | 0.25 | 0.26 | 0.25 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.02 | -0.73 | -1.04 | 0.38 | -0.21 | -0.73 | -1.04 |
| 2014 | 0.00 | 0.75 | 0.04 | -0.73 | -2.11 | 0.75 | 0.04 |
| 2015 | 0.72 | 1.63 | 1.16 | 2.66 | 1.59 | 1.63 | 1.16 |
| 2016 | 0.17 | -0.61 | -1.10 | -0.20 | -1.36 | -0.61 | -1.10 |
| 2017 | 0.52 | 1.64 | 1.11 | 2.04 | 0.85 | 1.64 | 1.11 |
| 2018 | 0.32 | 0.81 | 0.27 | 0.43 | -0.65 | 0.81 | 0.27 |
| 2019 | -0.29 | -0.71 | -1.28 | -1.74 | -2.83 | -0.71 | -1.28 |
| 2020 | 0.14 | 0.64 | 0.21 | -0.07 | -0.86 | 0.64 | 0.21 |
| 2021 | 0.78 | 2.50 | 2.03 | 2.81 | 1.79 | 2.50 | 2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -57% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.65% against 0.68%).
- Against the market: long side 0.90% a year (Sharpe 0.51), short side -0.23% (Sharpe -0.14; positive = its names lagged the market); long share 135%. Raw: long 7.08%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.21% | 0.34 | 0.24 |
| mid | 49% | 0.33% | 0.41 | 0.28 |
| high | 20% | 0.14% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESL@2004-01-02 |  | -0.072% | -10.6% | 1456 |
| PKE@2004-01-02 | PKE | -0.060% | -8.7% | 67 |
| VRNT@2004-01-02 | VRNT | -0.043% | -6.3% | 2151 |
| STMP@2004-01-02 |  | 0.039% | 5.7% | 2078 |
| BOBE@2004-01-02 |  | 0.034% | 5.0% | 1160 |
| MW@2004-01-02 | TLRD | 0.033% | 4.9% | 1582 |
| FDS@2004-01-02 | FDS | -0.031% | -4.6% | 2151 |
| UNF@2004-01-02 | UNF | 0.030% | 4.5% | 2145 |
| MOT@2004-01-02 | MSI | 0.030% | 4.4% | 2118 |
| TIBX@2004-01-02 |  | -0.030% | -4.4% | 386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.12537 | 5.7% | 0.7137% | 10.5% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | -0.12084 | -3.2% | 0.3814% | 5.6% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | -0.12803 | 2.7% | -0.3472% | -5.1% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.13965 | -2.2% | -0.3092% | -4.5% |  |
| 2013-06-21 | CMN@2004-01-02 | CMN | -0.07255 | 4.1% | -0.2940% | -4.3% |  |
| 2013-06-27 | VRNT@2004-01-02 | VRNT | -0.09576 | 3.1% | -0.2922% | -4.3% |  |
| 2013-06-20 | ESL@2004-01-02 | ESL | -0.12291 | -2.3% | 0.2769% | 4.1% |  |
| 2013-06-24 | DBRN@2004-01-02 | ASNA | -0.13131 | -2.1% | 0.2711% | 4.0% |  |
| 2013-06-27 | MW@2004-01-02 | MW | 0.10174 | 2.6% | 0.2623% | 3.9% |  |
| 2013-06-19 | CMN@2004-01-02 | CMN | -0.10562 | -2.4% | 0.2530% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -68% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.55% against 0.57%).
- Against the market: long side 0.87% a year (Sharpe 0.48), short side -0.32% (Sharpe -0.18; positive = its names lagged the market); long share 157%. Raw: long 7.06%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.06% | 0.10 | 0.24 |
| mid | 41% | 0.23% | 0.34 | 0.28 |
| high | 49% | 0.28% | 0.52 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PKE@2004-01-02 | PKE | -0.068% | -11.9% | 64 |
| BOBE@2004-01-02 |  | 0.043% | 7.5% | 1085 |
| SONC@2004-01-02 |  | -0.035% | -6.2% | 1215 |
| CMTL@2004-01-02 | CMTL | 0.034% | 6.0% | 1143 |
| VRNT@2004-01-02 | VRNT | -0.033% | -5.7% | 1864 |
| MLHR@2004-01-02 | MLKN | 0.028% | 5.0% | 1963 |
| UNF@2004-01-02 | UNF | 0.027% | 4.7% | 1872 |
| HRB@2004-01-02 | HRB | -0.027% | -4.6% | 568 |
| ESL@2004-01-02 |  | -0.026% | -4.6% | 1230 |
| FNSR@2004-01-02 |  | 0.024% | 4.2% | 1536 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.11311 | 5.7% | 0.6439% | 11.2% |  |
| 2013-06-20 | ESL@2004-01-02 | ESL | -0.15958 | -2.3% | 0.3596% | 6.3% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | -0.10149 | -3.2% | 0.3203% | 5.6% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.13860 | -2.2% | -0.3068% | -5.4% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | -0.11048 | 2.7% | -0.2996% | -5.2% |  |
| 2013-06-19 | CMN@2004-01-02 | CMN | -0.10562 | -2.4% | 0.2530% | 4.4% |  |
| 2013-06-24 | DBRN@2004-01-02 | ASNA | -0.11263 | -2.1% | 0.2325% | 4.1% |  |
| 2013-06-24 | ESL@2004-01-02 | ESL | -0.11932 | -1.9% | 0.2234% | 3.9% |  |
| 2013-06-21 | CMN@2004-01-02 | CMN | -0.05189 | 4.1% | -0.2102% | -3.7% |  |
| 2013-06-24 | ADBE@2004-01-02 | ADBE | 0.07983 | -2.6% | -0.2086% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.27 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **39,412**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
