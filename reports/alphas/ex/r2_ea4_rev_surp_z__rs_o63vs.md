# r2_ea4_rev_surp_z__rs_o63vs

EA4 control: the raw revenue surprise (unscaled) on the same own-scale releases, held 63 sessions, inverse-volatility sizing: does the scaling matter in the best form?.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 4.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0052 / 4.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.59 |
| residual Sharpe after momentum and reversal | 0.48 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.64 |
| rank IC x 100 | 0.46 | 0.49 |
| IC t-stat | 4.70 | 4.81 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.75 |
| Sharpe, gross, best-net half-life | 0.44 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.48** | 0.23 | 0.00 | 0.50 |
| unsmoothed (h0) | 0.60 | 0.48 | 0.23 | 0.00 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.20 | 0.07 | -0.06 | 0.11 | 0.67 | -0.05 | 0.41 | 0.11 | -0.37 | -0.33 | -0.29 | -0.26 | 0.44 | 0.60 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.60 | -0.03% | 0.71% | 5.7% |
| 2 | -0.01 | 0.47 | -0.02% | 0.52% | 4.1% |
| 5 | -0.01 | 0.43 | -0.01% | 0.45% | 3.6% |
| 10 | 0.01 | 0.40 | 0.01% | 0.41% | 3.3% |
| 20 | 0.04 | 0.39 | 0.07% | 0.38% | 3.0% |
| 40 | 0.11 | 0.42 | 0.19% | 0.34% | 2.7% |
| 60 | 0.14 | 0.44 | 0.26% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.44 | 0.43 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 | 0.40 | 0.40 | 0.40 | 0.39 | 0.38 | 0.36 | 0.37 | 0.37 | 0.37 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.33 | 1.38 | 0.73 | 1.38 | 0.73 | 0.77 | 0.41 |
| 2014 | 0.18 | 0.34 | -0.82 | 0.34 | -0.82 | 1.35 | 0.78 |
| 2015 | 0.99 | 1.82 | 1.15 | 1.82 | 1.15 | 1.34 | 1.00 |
| 2016 | 0.00 | -2.35 | -3.10 | -2.35 | -3.10 | -2.37 | -2.70 |
| 2017 | 0.61 | 1.94 | 0.98 | 1.94 | 0.98 | 2.26 | 1.82 |
| 2018 | 0.41 | 1.24 | 0.38 | 1.24 | 0.38 | 1.17 | 0.76 |
| 2019 | 0.18 | -0.02 | -0.68 | -0.02 | -0.68 | -0.56 | -0.89 |
| 2020 | 0.69 | 0.78 | 0.35 | 0.78 | 0.35 | 0.63 | 0.43 |
| 2021 | 0.69 | 0.88 | 0.26 | 0.88 | 0.26 | 0.80 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -52% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.98% against 0.90%).
- Against the market: long side 0.91% a year (Sharpe 0.70), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 7.15%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.08% | 0.12 | 0.27 |
| mid | 47% | 0.42% | 0.58 | 0.28 |
| high | 44% | 0.39% | 0.53 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.046% | 5.2% | 1085 |
| IHS@2005-11-11 | INFO | -0.042% | -4.7% | 1960 |
| ALOG@2004-01-02 |  | 0.038% | 4.3% | 1223 |
| PKE@2004-01-02 | PKE | -0.038% | -4.2% | 64 |
| SONC@2004-01-02 |  | -0.036% | -4.0% | 1215 |
| ADSK@2004-01-02 | ADSK | 0.036% | 4.0% | 2102 |
| SNX@2004-01-02 | SNX | 0.033% | 3.6% | 1989 |
| BKS@2004-01-02 | BKS | -0.032% | -3.6% | 1202 |
| AYI@2004-01-02 | AYI | 0.032% | 3.6% | 2086 |
| ESL@2004-01-02 |  | -0.032% | -3.5% | 1233 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.09865 | 5.7% | 0.5616% | 6.3% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.02036 | 14.1% | 0.2880% | 3.2% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02813 | 10.2% | 0.2865% | 3.2% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.12442 | -2.2% | 0.2739% | 3.1% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.11797 | -2.2% | -0.2612% | -2.9% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.07619 | -3.3% | -0.2518% | -2.8% |  |
| 2013-06-26 | BKS@2004-01-02 | BKS | -0.04481 | 5.4% | -0.2440% | -2.7% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | 0.07667 | -3.2% | -0.2420% | -2.7% |  |
| 2013-07-08 | ALOG@2004-01-02 | ALOG | -0.05027 | -4.7% | 0.2362% | 2.6% |  |
| 2013-06-20 | ADSK@2004-01-02 | ADSK | -0.08820 | -2.7% | 0.2348% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.49 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **31,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
