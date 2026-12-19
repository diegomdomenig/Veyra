# r2_an52_pt_batch_relative__h21

As main, DECAY over 21 sessions.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.49 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.49 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 33% / 34% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 1.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.28 |
| best-gross half-life | 5 | 40 |
| Sharpe, gross, unsmoothed | 0.33 | 0.20 |
| residual Sharpe after momentum and reversal | 0.49 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.33 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.79 | 1.45 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.64 |
| Sharpe, gross, best-net half-life | 0.50 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.51 | **0.49** | 0.21 | -0.07 | 0.09 |
| unsmoothed (h0) | 0.33 | 0.33 | 0.18 | -0.09 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.03 | 0.05 | -0.04 | -0.04 | 0.31 | 0.04 | 0.16 | 0.10 | -0.17 | -0.18 | -0.16 | -0.13 | 0.12 | 0.13 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.33 | -0.43% | 1.44% | 11.5% |
| 2 | 0.10 | 0.42 | 0.34% | 0.99% | 7.8% |
| 5 | 0.25 | 0.51 | 0.81% | 0.74% | 5.9% |
| 10 | 0.23 | 0.44 | 0.78% | 0.56% | 4.5% |
| 20 | 0.29 | 0.45 | 1.02% | 0.44% | 3.5% |
| 40 | 0.37 | 0.50 | 1.44% | 0.35% | 2.8% |
| 60 | 0.36 | 0.49 | 1.47% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.12 | 0.14 | 0.13 | 0.11 | 0.12 | 0.15 | 0.11 | 0.07 | 0.09 | 0.08 | 0.12 | 0.11 | 0.11 | 0.10 | 0.16 | 0.09 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.25 | -0.11 | 0.18 | -0.39 | 1.18 | 0.97 |
| 2013 | -0.08 | 0.09 | -0.32 | -0.90 | -1.67 | 0.18 | -0.07 |
| 2014 | 0.46 | 2.52 | 2.43 | 1.67 | 1.53 | 0.66 | 0.59 |
| 2015 | nan | n/a | n/a | n/a | n/a | 0.77 | 0.73 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.17 | -0.52 | -0.75 | -0.33 | -0.76 | 0.14 | -0.05 |
| 2019 | 0.04 | 0.86 | 0.56 | 1.07 | 0.56 | 0.08 | -0.10 |
| 2020 | 0.27 | 1.01 | 0.63 | 0.91 | 0.29 | 0.69 | 0.48 |
| 2021 | 0.23 | -0.50 | -0.94 | 0.02 | -0.68 | 0.55 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.51

- Top 1% of name-days: 42% of the gross P&L (33% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.58% against 1.69%).
- Against the market: long side 0.59% a year (Sharpe 0.16), short side 1.08% (Sharpe 0.29; positive = its names lagged the market); long share 36%. Raw: long 5.46%, short -3.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.08% | 0.04 | 0.04 |
| mid | 49% | 0.83% | 0.38 | 0.13 |
| high | 46% | 0.77% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SYRG@2011-07-27 | SYRG | 0.449% | 26.6% | 24 |
| CXO@2007-08-03 |  | -0.344% | -20.4% | 890 |
| ARO@2004-01-02 | ARO | 0.344% | 20.4% | 400 |
| SAGE@2014-07-18 | SAGE | 0.302% | 17.9% | 602 |
| WLL@2004-01-02 | WLL | 0.273% | 16.2% | 580 |
| LEAP@2005-06-29 | LEAP | -0.268% | -15.9% | 226 |
| TEN@2004-01-02 | TEN | -0.266% | -15.8% | 526 |
| MUR@2004-01-02 | MUR | -0.222% | -13.2% | 701 |
| SM@2004-01-02 | SM | 0.163% | 9.7% | 719 |
| MMR@2004-01-02 |  | 0.151% | 8.9% | 162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.21469 | 14.8% | 3.1690% | 18.8% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.21686 | -11.6% | -2.5114% | -14.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02570 | 87.0% | 2.2355% | 13.3% |  |
| 2019-08-01 | WLL@2004-01-02 | WLL | -0.03852 | -38.7% | 1.4904% | 8.8% |  |
| 2014-10-31 | SYRG@2011-07-27 | SYRG | 0.19918 | 7.2% | 1.4365% | 8.5% |  |
| 2014-11-04 | SYRG@2011-07-27 | SYRG | 0.15968 | -8.4% | -1.3443% | -8.0% |  |
| 2019-09-05 | TEN@2004-01-02 | TEN | -0.07156 | 17.7% | -1.2647% | -7.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01065 | 112.4% | -1.1967% | -7.1% |  |
| 2014-10-23 | SYRG@2011-07-27 | SYRG | 0.20377 | 5.8% | 1.1882% | 7.0% |  |
| 2014-11-20 | SYRG@2011-07-27 | SYRG | 0.17783 | 6.6% | 1.1731% | 7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 131% of the gross P&L (18% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.93% against 1.13%).
- Against the market: long side -1.11% a year (Sharpe -0.28), short side 2.23% (Sharpe 0.59; positive = its names lagged the market); long share -99%. Raw: long 2.30%, short -1.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.34% | 0.17 | 0.04 |
| mid | 45% | 0.51% | 0.20 | 0.12 |
| high | 25% | 0.28% | 0.10 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SYRG@2011-07-27 | SYRG | 0.377% | 33.4% | 14 |
| WLL@2004-01-02 | WLL | 0.369% | 32.7% | 203 |
| CXO@2007-08-03 |  | -0.353% | -31.3% | 437 |
| ARO@2004-01-02 | ARO | 0.319% | 28.3% | 40 |
| CLR@2007-05-15 | CLR | 0.310% | 27.4% | 505 |
| XEC@2004-01-02 | XEC | -0.264% | -23.4% | 615 |
| RGNX@2015-09-17 | RGNX | -0.221% | -19.6% | 133 |
| SQ@2015-11-19 | SQ | -0.217% | -19.2% | 191 |
| CNC@2004-01-02 | CNC | -0.214% | -19.0% | 308 |
| BLUE@2013-06-19 | BLUE | 0.193% | 17.1% | 164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.21448 | 14.8% | 3.1660% | 28.1% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.21627 | -11.6% | -2.5046% | -22.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02833 | 87.0% | 2.4644% | 21.9% |  |
| 2019-08-01 | WLL@2004-01-02 | WLL | -0.03925 | -38.7% | 1.5187% | 13.5% |  |
| 2014-10-31 | SYRG@2011-07-27 | SYRG | 0.20089 | 7.2% | 1.4488% | 12.8% |  |
| 2014-11-04 | SYRG@2011-07-27 | SYRG | 0.16335 | -8.4% | -1.3751% | -12.2% |  |
| 2018-12-20 | BLUE@2013-06-19 | BLUE | -0.22737 | -5.9% | 1.3310% | 11.8% |  |
| 2019-09-05 | TEN@2004-01-02 | TEN | -0.07378 | 17.7% | -1.3040% | -11.6% |  |
| 2014-10-23 | SYRG@2011-07-27 | SYRG | 0.20377 | 5.8% | 1.1882% | 10.5% |  |
| 2019-09-16 | JAG@2017-01-27 | JAG | -0.08134 | 14.0% | -1.1418% | -10.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.14 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **92,885**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
