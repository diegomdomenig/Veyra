# r2_ea5_surp_rev_margin_split

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(rev) + 0.25 z(margin), linear decay over 42 sessions (catalogue).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -168% / 14% / 32% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.27 |
| residual Sharpe after momentum and reversal | 0.06 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.38 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 3.04 | 3.08 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.81 |
| Sharpe, gross, best-net half-life | 0.23 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.06** | 0.19 | -0.01 | 0.27 |
| unsmoothed (h0) | 0.18 | 0.05 | 0.14 | -0.00 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.01 | -0.02 | 0.03 | 0.07 | 0.44 | 0.02 | 0.09 | 0.14 | -0.18 | -0.18 | -0.06 | -0.12 | 0.16 | 0.25 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 0.18 | -1.73% | 1.80% | 14.3% |
| 2 | -0.99 | -0.10 | -1.58% | 1.19% | 9.4% |
| 5 | -0.71 | -0.02 | -1.09% | 0.82% | 6.5% |
| 10 | -0.47 | 0.07 | -0.72% | 0.59% | 4.6% |
| 20 | -0.30 | 0.13 | -0.47% | 0.45% | 3.5% |
| 40 | -0.17 | 0.20 | -0.28% | 0.37% | 2.9% |
| 60 | -0.11 | 0.23 | -0.19% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.16 | 0.16 | 0.13 | 0.14 | 0.16 | 0.19 | 0.17 | 0.18 | 0.17 | 0.18 | 0.20 | 0.15 | 0.16 | 0.14 | 0.14 | 0.13 | 0.14 | 0.14 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -0.14 | -0.37 | -0.17 | -0.81 | -0.14 | -0.37 |
| 2013 | 0.27 | 1.00 | 0.46 | 1.33 | -0.30 | 1.00 | 0.46 |
| 2014 | 0.25 | 1.79 | 1.27 | 1.78 | -0.03 | 1.79 | 1.27 |
| 2015 | 0.57 | 1.80 | 1.51 | 0.82 | -0.26 | 1.80 | 1.51 |
| 2016 | 0.12 | -2.07 | -2.39 | -0.94 | -2.43 | -2.07 | -2.39 |
| 2017 | 0.43 | 1.81 | 1.43 | 0.74 | -0.73 | 1.81 | 1.43 |
| 2018 | 0.03 | -0.93 | -1.40 | -0.37 | -1.86 | -0.93 | -1.40 |
| 2019 | -0.11 | -1.51 | -1.95 | -2.18 | -3.60 | -1.51 | -1.95 |
| 2020 | -0.05 | -0.56 | -0.88 | -0.81 | -1.81 | -0.56 | -0.88 |
| 2021 | 0.73 | 1.44 | 1.16 | 1.82 | 0.74 | 1.44 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -168% of the gross P&L (14% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.38% against 0.39%).
- Against the market: long side 0.43% a year (Sharpe 0.30), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 114%. Raw: long 8.08%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.07% | 0.08 | 0.32 |
| mid | 117% | 0.46% | 0.46 | 0.32 |
| high | -36% | -0.14% | -0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.135% | 34.5% | 2407 |
| TITN@2007-12-06 | TITN | 0.086% | 21.8% | 1042 |
| STMP@2004-01-02 |  | 0.057% | 14.5% | 2332 |
| WAG@2004-01-02 | WBA | -0.056% | -14.2% | 2400 |
| APOL@2004-01-02 |  | -0.050% | -12.8% | 1176 |
| ENDP@2004-01-02 | ENDP | -0.043% | -11.1% | 1797 |
| ALOG@2004-01-02 |  | -0.043% | -11.0% | 1525 |
| HZNP@2011-07-28 | HZNP | 0.040% | 10.3% | 1926 |
| TUSK@2016-10-14 | TUSK | 0.039% | 10.0% | 294 |
| MIND@2004-01-02 | MIND | -0.038% | -9.7% | 352 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.13567 | 5.6% | 0.7562% | 19.3% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.09372 | 7.3% | 0.6853% | 17.5% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.09635 | -6.4% | -0.6152% | -15.7% |  |
| 2012-06-29 | TITN@2007-12-06 | TITN | 0.07663 | 6.4% | 0.4885% | 12.5% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.09634 | 5.0% | 0.4819% | 12.3% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.09713 | 4.8% | 0.4709% | 12.0% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.12935 | -3.5% | -0.4526% | -11.6% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.10695 | -4.2% | 0.4497% | 11.5% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08054 | -5.0% | 0.4061% | 10.4% |  |
| 2012-06-19 | VRNT@2004-01-02 | VRNT | 0.11169 | 3.5% | 0.3883% | 9.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -248% of the gross P&L (15% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.30% against 0.30%).
- Against the market: long side 0.56% a year (Sharpe 0.32), short side -0.27% (Sharpe -0.15; positive = its names lagged the market); long share 192%. Raw: long 8.22%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.07% | -0.07 | 0.31 |
| mid | 164% | 0.50% | 0.47 | 0.32 |
| high | -43% | -0.13% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.110% | 36.4% | 1466 |
| TITN@2007-12-06 | TITN | 0.072% | 23.7% | 373 |
| BBBY@2004-01-02 | BBBY | -0.069% | -22.6% | 1353 |
| AZZ@2004-01-02 | AZZ | -0.066% | -21.7% | 1434 |
| APOL@2004-01-02 |  | -0.059% | -19.3% | 664 |
| VRNT@2004-01-02 | VRNT | -0.058% | -19.0% | 1488 |
| PETS@2004-01-23 | PETS | -0.057% | -18.7% | 1302 |
| KBH@2004-01-02 | KBH | -0.056% | -18.5% | 1428 |
| SGH@2017-05-24 | SGH | -0.049% | -16.2% | 588 |
| WOR@2004-01-02 | WOR | 0.049% | 16.1% | 1470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.10253 | -6.4% | -0.6547% | -21.6% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.08304 | 7.3% | 0.6072% | 20.0% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.10096 | 5.6% | 0.5628% | 18.6% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.09967 | 4.8% | 0.4832% | 15.9% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.09276 | 5.0% | 0.4640% | 15.3% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.12460 | -3.5% | -0.4359% | -14.4% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08266 | -5.0% | 0.4168% | 13.7% |  |
| 2012-06-13 | TITN@2007-12-06 | TITN | 0.10856 | -3.5% | -0.3788% | -12.5% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.05339 | 6.7% | 0.3561% | 11.7% |  |
| 2012-06-19 | VRNT@2004-01-02 | VRNT | 0.10237 | 3.5% | 0.3559% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.31 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **38,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
