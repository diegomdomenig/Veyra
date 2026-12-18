# r2_ea4_rev_surp_z__m4_o63vs

EA4 persistence: the mean of the latest and the previous 3 revenue surprises (at least 2 previous) over the firm's revenue-surprise std, own scale, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 6.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 6.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.69 | 0.55 |
| residual Sharpe after momentum and reversal | 0.56 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.64 |
| rank IC x 100 | 0.70 | 0.74 |
| IC t-stat | 6.41 | 5.99 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.80 |
| Sharpe, gross, best-net half-life | 0.70 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.70 | **0.56** | 0.26 | 0.02 | 0.47 |
| unsmoothed (h0) | 0.69 | 0.56 | 0.28 | 0.02 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.19 | 0.09 | -0.07 | 0.10 | 0.62 | -0.04 | 0.49 | 0.07 | -0.40 | -0.35 | -0.28 | -0.30 | 0.44 | 0.59 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.69 | 0.36% | 0.65% | 5.1% |
| 2 | 0.31 | 0.68 | 0.54% | 0.44% | 3.5% |
| 5 | 0.33 | 0.67 | 0.58% | 0.37% | 2.9% |
| 10 | 0.33 | 0.65 | 0.58% | 0.33% | 2.6% |
| 20 | 0.34 | 0.63 | 0.59% | 0.31% | 2.5% |
| 40 | 0.37 | 0.66 | 0.65% | 0.29% | 2.3% |
| 60 | 0.41 | 0.70 | 0.71% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.70 | 0.71 | 0.70 | 0.69 | 0.70 | 0.70 | 0.68 | 0.66 | 0.66 | 0.66 | 0.65 | 0.65 | 0.65 | 0.63 | 0.63 | 0.63 | 0.64 | 0.63 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.42 | -0.40 | -0.80 | 0.46 | -0.23 | -0.40 | -0.80 |
| 2014 | 0.59 | 2.41 | 1.88 | 2.15 | 1.21 | 2.41 | 1.88 |
| 2015 | 1.08 | 1.61 | 1.25 | 1.40 | 0.82 | 1.61 | 1.25 |
| 2016 | -0.00 | -1.58 | -1.90 | -1.98 | -2.53 | -1.58 | -1.90 |
| 2017 | 1.19 | 2.88 | 2.50 | 2.72 | 2.05 | 2.88 | 2.50 |
| 2018 | 0.55 | 1.65 | 1.29 | 1.54 | 0.88 | 1.65 | 1.29 |
| 2019 | 0.29 | -0.70 | -1.08 | -0.54 | -1.14 | -0.70 | -1.08 |
| 2020 | 0.85 | 0.72 | 0.51 | 0.64 | 0.33 | 0.72 | 0.51 |
| 2021 | 1.20 | 1.21 | 0.94 | 1.51 | 1.06 | 1.21 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.70

- Top 1% of name-days: -60% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.30% against 1.21%).
- Against the market: long side 1.09% a year (Sharpe 0.67), short side 0.11% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 7.32%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.13% | 0.20 | 0.24 |
| mid | 47% | 0.56% | 0.73 | 0.27 |
| high | 42% | 0.51% | 0.58 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TIBX@2004-01-02 |  | -0.092% | -7.6% | 386 |
| BOBE@2004-01-02 |  | 0.062% | 5.1% | 1160 |
| SONC@2004-01-02 |  | -0.060% | -4.9% | 1390 |
| RHAT@2004-01-02 |  | 0.057% | 4.7% | 1539 |
| ALOG@2004-01-02 |  | -0.049% | -4.0% | 1272 |
| IHS@2005-11-11 | INFO | -0.047% | -3.9% | 2149 |
| UNF@2004-01-02 | UNF | 0.046% | 3.8% | 2145 |
| ESL@2004-01-02 |  | -0.046% | -3.8% | 1459 |
| WAG@2004-01-02 | WBA | -0.045% | -3.7% | 2146 |
| ADBE@2004-01-02 | ADBE | 0.040% | 3.3% | 2150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | ZQK@2004-01-02 | ZQK | -0.10598 | -4.6% | 0.4899% | 4.1% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.08185 | 5.7% | -0.4665% | -3.9% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.06990 | 5.7% | 0.3980% | 3.3% |  |
| 2013-06-20 | LULU@2007-07-30 | LULU | 0.10598 | -3.4% | -0.3577% | -3.0% |  |
| 2013-06-24 | ZQK@2004-01-02 | ZQK | -0.09124 | -3.7% | 0.3340% | 2.8% |  |
| 2013-06-21 | ZQK@2004-01-02 | ZQK | -0.10153 | -2.9% | 0.2952% | 2.4% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.06132 | 4.0% | -0.2433% | -2.0% |  |
| 2013-06-26 | ZQK@2004-01-02 | ZQK | -0.07440 | 3.3% | -0.2431% | -2.0% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.07136 | -3.2% | -0.2252% | -1.9% |  |
| 2013-06-18 | ALOG@2004-01-02 | ALOG | 0.14311 | 1.5% | 0.2165% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -49% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.33% against 1.22%).
- Against the market: long side 1.29% a year (Sharpe 0.80), short side -0.08% (Sharpe -0.05; positive = its names lagged the market); long share 106%. Raw: long 7.53%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.18% | 0.27 | 0.24 |
| mid | 46% | 0.56% | 0.72 | 0.28 |
| high | 39% | 0.48% | 0.54 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.092% | 7.6% | 1085 |
| SONC@2004-01-02 |  | -0.078% | -6.4% | 1215 |
| TIBX@2004-01-02 |  | -0.053% | -4.3% | 313 |
| UNF@2004-01-02 | UNF | 0.051% | 4.2% | 1936 |
| RHAT@2004-01-02 |  | 0.046% | 3.8% | 1455 |
| PKE@2004-01-02 | PKE | -0.044% | -3.6% | 64 |
| ADSK@2004-01-02 | ADSK | 0.040% | 3.3% | 2102 |
| WAG@2004-01-02 | WBA | -0.036% | -3.0% | 2020 |
| ESL@2004-01-02 |  | -0.035% | -2.9% | 1233 |
| IHS@2005-11-11 | INFO | -0.035% | -2.9% | 1960 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | ZQK@2004-01-02 | ZQK | -0.08888 | -4.6% | 0.4108% | 3.4% |  |
| 2013-06-24 | TIBX@2004-01-02 | TIBX | -0.10829 | -3.7% | 0.4016% | 3.3% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.06228 | 5.7% | 0.3545% | 2.9% |  |
| 2013-06-21 | IHS@2005-11-11 | IHS | -0.09884 | -3.2% | 0.3146% | 2.6% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.05290 | 5.7% | -0.3015% | -2.5% |  |
| 2013-06-20 | LULU@2007-07-30 | LULU | 0.08888 | -3.4% | -0.3000% | -2.5% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.11551 | 2.5% | -0.2906% | -2.4% |  |
| 2013-06-26 | TIBX@2004-01-02 | TIBX | -0.10526 | 2.5% | -0.2673% | -2.2% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.06634 | 4.0% | -0.2632% | -2.2% |  |
| 2013-06-25 | IHS@2005-11-11 | IHS | -0.08695 | 2.9% | -0.2490% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.69 | 1.00 |

## Trials

Trials in this window, every evaluation counted: **31,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
