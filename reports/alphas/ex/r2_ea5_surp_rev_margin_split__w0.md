# r2_ea5_surp_rev_margin_split__w0

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(rev) alone (weights 1, 0), linear decay over 42 sessions.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -194% / 14% / 39% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.08 | 0.15 |
| residual Sharpe after momentum and reversal | -0.02 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.33 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 3.21 | 3.30 |
| P&L t-stat, gross, unsmoothed | 0.25 | 0.47 |
| Sharpe, gross, best-net half-life | 0.19 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.19 | **-0.02** | 0.20 | -0.00 | 0.32 |
| unsmoothed (h0) | 0.08 | -0.08 | 0.14 | -0.00 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.06 | -0.01 | 0.00 | 0.06 | 0.48 | 0.00 | 0.17 | 0.14 | -0.22 | -0.23 | -0.12 | -0.18 | 0.24 | 0.29 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.08 | -1.94% | 1.83% | 14.5% |
| 2 | -0.99 | -0.04 | -1.50% | 1.20% | 9.6% |
| 5 | -0.76 | -0.03 | -1.11% | 0.83% | 6.6% |
| 10 | -0.55 | 0.01 | -0.81% | 0.59% | 4.6% |
| 20 | -0.38 | 0.07 | -0.57% | 0.44% | 3.5% |
| 40 | -0.23 | 0.15 | -0.36% | 0.37% | 2.9% |
| 60 | -0.16 | 0.19 | -0.27% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.19 | 0.17 | 0.19 | 0.19 | 0.20 | 0.20 | 0.19 | 0.17 | 0.18 | 0.16 | 0.15 | 0.13 | 0.13 | 0.12 | 0.09 | 0.11 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | -0.19 | -0.42 | 0.07 | -0.61 | -0.19 | -0.42 |
| 2013 | 0.15 | 0.48 | -0.07 | 0.58 | -1.25 | 0.48 | -0.07 |
| 2014 | 0.19 | 1.10 | 0.51 | 1.86 | -0.38 | 1.10 | 0.51 |
| 2015 | 0.51 | 1.89 | 1.58 | 0.81 | -0.39 | 1.89 | 1.58 |
| 2016 | -0.05 | -2.65 | -2.99 | -2.46 | -4.00 | -2.65 | -2.99 |
| 2017 | 0.32 | 1.93 | 1.55 | 0.01 | -1.51 | 1.93 | 1.55 |
| 2018 | 0.12 | -0.18 | -0.64 | 0.10 | -1.45 | -0.18 | -0.64 |
| 2019 | 0.19 | -1.11 | -1.53 | -1.08 | -2.45 | -1.11 | -1.53 |
| 2020 | 0.12 | -0.28 | -0.59 | -0.43 | -1.44 | -0.28 | -0.59 |
| 2021 | 0.73 | 1.57 | 1.23 | 1.66 | 0.46 | 1.57 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.19

- Top 1% of name-days: -194% of the gross P&L (14% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.36% against 0.31%).
- Against the market: long side 0.47% a year (Sharpe 0.34), short side -0.18% (Sharpe -0.12; positive = its names lagged the market); long share 160%. Raw: long 8.12%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.01% | -0.01 | 0.31 |
| mid | 131% | 0.40% | 0.42 | 0.32 |
| high | -27% | -0.08% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.135% | 43.6% | 2407 |
| TITN@2007-12-06 | TITN | 0.088% | 28.7% | 1042 |
| WAG@2004-01-02 | WBA | -0.061% | -19.6% | 2400 |
| STMP@2004-01-02 |  | 0.053% | 17.1% | 2332 |
| ENDP@2004-01-02 | ENDP | -0.048% | -15.5% | 1797 |
| ALOG@2004-01-02 |  | -0.045% | -14.5% | 1525 |
| APOL@2004-01-02 |  | -0.042% | -13.6% | 1176 |
| HZNP@2011-07-28 | HZNP | 0.039% | 12.5% | 1926 |
| MIND@2004-01-02 | MIND | -0.038% | -12.2% | 352 |
| TUSK@2016-10-14 | TUSK | 0.037% | 12.1% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.13678 | 5.6% | 0.7624% | 24.7% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.09247 | 7.3% | 0.6762% | 21.9% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.09459 | -6.4% | -0.6040% | -19.6% |  |
| 2012-06-29 | TITN@2007-12-06 | TITN | 0.07552 | 6.4% | 0.4814% | 15.6% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.09496 | 5.0% | 0.4750% | 15.4% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.09513 | 4.8% | 0.4612% | 15.0% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.10776 | -4.2% | 0.4531% | 14.7% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08960 | -5.0% | 0.4517% | 14.7% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.12700 | -3.5% | -0.4443% | -14.4% |  |
| 2012-06-19 | VRNT@2004-01-02 | VRNT | 0.11438 | 3.5% | 0.3977% | 12.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -647% of the gross P&L (15% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.18% against 0.13%).
- Against the market: long side 0.47% a year (Sharpe 0.27), short side -0.36% (Sharpe -0.20; positive = its names lagged the market); long share 400%. Raw: long 8.14%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.01% | -0.01 | 0.30 |
| mid | 176% | 0.23% | 0.22 | 0.32 |
| high | -71% | -0.09% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.112% | 85.0% | 1466 |
| TITN@2007-12-06 | TITN | 0.092% | 70.2% | 373 |
| APOL@2004-01-02 |  | -0.072% | -54.8% | 664 |
| AZZ@2004-01-02 | AZZ | -0.060% | -45.9% | 1434 |
| BBBY@2004-01-02 | BBBY | -0.054% | -41.3% | 1353 |
| KBH@2004-01-02 | KBH | -0.053% | -40.7% | 1428 |
| WOR@2004-01-02 | WOR | 0.053% | 40.1% | 1470 |
| CMN@2004-01-02 |  | 0.051% | 38.8% | 1403 |
| SGH@2017-05-24 | SGH | -0.051% | -38.5% | 588 |
| KMX@2004-01-02 | KMX | 0.049% | 37.1% | 1560 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.10165 | -6.4% | -0.6491% | -49.5% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.08168 | 7.3% | 0.5973% | 45.5% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.10211 | 5.6% | 0.5692% | 43.4% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.09396 | -5.0% | 0.4737% | 36.1% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.09712 | 4.8% | 0.4708% | 35.9% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.09198 | 5.0% | 0.4601% | 35.1% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.12251 | -3.5% | -0.4286% | -32.7% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08691 | 4.6% | -0.3976% | -30.3% |  |
| 2012-06-19 | VRNT@2004-01-02 | VRNT | 0.11010 | 3.5% | 0.3828% | 29.2% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.05588 | 6.7% | 0.3728% | 28.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.25 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **38,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
