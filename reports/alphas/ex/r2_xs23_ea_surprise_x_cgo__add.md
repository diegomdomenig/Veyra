# r2_xs23_ea_surprise_x_cgo__add

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; zs(SURP) + zs(z CGO), each z-scored among the live release names each session (variant d, the additive comparison); decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0082 / 4.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.70% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | -0.03 |
| residual Sharpe after momentum and reversal | 0.48 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.36 |
| rank IC x 100 | 0.69 | 0.86 |
| IC t-stat | 4.85 | 4.61 |
| P&L t-stat, gross, unsmoothed | 0.52 | -0.10 |
| Sharpe, gross, best-net half-life | 0.56 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.83 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.48** | 0.78 | 0.00 | 0.77 |
| unsmoothed (h0) | 0.17 | -0.34 | 0.74 | 0.00 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.12 | 0.04 | -0.03 | -0.02 | 0.83 | -0.01 | 0.54 | 0.13 | -0.40 | -0.41 | -0.24 | -0.32 | 0.35 | 0.83 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.17 | -1.16% | 1.56% | 12.4% |
| 2 | -0.06 | 0.26 | -0.24% | 1.01% | 8.0% |
| 5 | 0.12 | 0.36 | 0.45% | 0.72% | 5.7% |
| 10 | 0.22 | 0.42 | 0.89% | 0.53% | 4.2% |
| 20 | 0.31 | 0.47 | 1.25% | 0.42% | 3.3% |
| 40 | 0.38 | 0.53 | 1.55% | 0.36% | 2.8% |
| 60 | 0.42 | 0.56 | 1.70% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.73 | 0.74 | 0.74 | 0.77 | 0.80 | 0.79 | 0.77 | 0.78 | 0.78 | 0.77 | 0.73 | 0.72 | 0.69 | 0.69 | 0.69 | 0.68 | 0.69 | 0.69 | 0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | -0.36 | -0.54 | -1.00 | -1.44 | -0.36 | -0.54 |
| 2013 | 0.47 | 0.57 | 0.34 | 0.05 | -0.67 | 0.57 | 0.34 |
| 2014 | 0.22 | 1.03 | 0.79 | -0.35 | -1.10 | 1.03 | 0.79 |
| 2015 | 1.40 | 1.83 | 1.71 | 1.29 | 0.85 | 1.83 | 1.71 |
| 2016 | 0.07 | -1.70 | -1.84 | -2.43 | -3.02 | -1.70 | -1.84 |
| 2017 | 0.82 | 1.59 | 1.42 | 0.67 | 0.06 | 1.59 | 1.42 |
| 2018 | 1.02 | 1.00 | 0.83 | 1.06 | 0.47 | 1.00 | 0.83 |
| 2019 | 0.61 | -0.02 | -0.17 | -0.08 | -0.56 | -0.02 | -0.17 |
| 2020 | 0.90 | 0.75 | 0.65 | 0.37 | 0.08 | 0.75 | 0.65 |
| 2021 | 1.29 | 1.13 | 1.00 | 1.07 | 0.64 | 1.13 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -93% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.51% against 2.27%).
- Against the market: long side 1.46% a year (Sharpe 0.70), short side 0.80% (Sharpe 0.33; positive = its names lagged the market); long share 65%. Raw: long 9.15%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.27% | 0.18 | 0.32 |
| mid | 64% | 1.45% | 0.79 | 0.32 |
| high | 24% | 0.55% | 0.29 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | 0.056% | 2.5% | 1362 |
| MOV@2004-01-02 | MOV | -0.056% | -2.5% | 2408 |
| STMP@2004-01-02 |  | 0.053% | 2.3% | 2331 |
| WAG@2004-01-02 | WBA | -0.052% | -2.3% | 2399 |
| FIVN@2014-04-04 | FIVN | 0.048% | 2.1% | 1298 |
| OCN@2004-01-02 | OCN | 0.044% | 1.9% | 918 |
| BTE@2006-03-27 | BTE | 0.043% | 1.9% | 429 |
| OCZ@2010-04-23 | OCZ | -0.042% | -1.9% | 56 |
| ITMN@2004-01-02 |  | -0.040% | -1.8% | 475 |
| HUBS@2014-10-09 | HUBS | 0.040% | 1.8% | 1548 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03958 | -15.2% | 0.6008% | 2.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07327 | 7.6% | -0.5581% | -2.5% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05063 | 11.0% | -0.5566% | -2.5% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.07391 | 7.3% | -0.5416% | -2.4% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06724 | -6.8% | 0.4573% | 2.0% |  |
| 2012-06-21 | THO@2004-01-02 | THO | 0.08258 | -5.4% | -0.4429% | -2.0% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.06022 | -6.0% | 0.3633% | 1.6% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01146 | 30.1% | -0.3453% | -1.5% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.06223 | -5.4% | -0.3359% | -1.5% |  |
| 2012-06-08 | UNFI@2004-01-02 | UNFI | 0.12165 | 2.7% | 0.3336% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -534% of the gross P&L (16% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.83% against 0.64%).
- Against the market: long side 1.18% a year (Sharpe 0.60), short side -0.55% (Sharpe -0.21; positive = its names lagged the market); long share 188%. Raw: long 8.88%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -66% | -0.43% | -0.30 | 0.32 |
| mid | 135% | 0.87% | 0.48 | 0.32 |
| high | 31% | 0.20% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OCZ@2010-04-23 | OCZ | -0.074% | -11.4% | 50 |
| NAV@2004-01-02 |  | 0.065% | 10.1% | 1835 |
| PETS@2004-01-23 | PETS | -0.049% | -7.6% | 1595 |
| BE@2018-07-25 | BE | -0.048% | -7.5% | 388 |
| CASY@2004-01-02 | CASY | 0.047% | 7.2% | 1815 |
| BTE@2006-03-27 | BTE | 0.046% | 7.2% | 305 |
| ATI@2004-01-02 | ATI | -0.046% | -7.2% | 1743 |
| LEAP@2005-06-29 | LEAP | -0.043% | -6.7% | 298 |
| BBBY@2004-01-02 | BBBY | -0.043% | -6.7% | 1802 |
| TSLA@2010-06-29 | TSLA | 0.043% | 6.7% | 1846 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.09288 | 7.3% | -0.6805% | -10.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07071 | 7.6% | -0.5386% | -8.4% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.02231 | 23.0% | -0.5137% | -8.0% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.09152 | -5.5% | 0.5063% | 7.9% |  |
| 2012-06-13 | NAV@2004-01-02 | NAV | -0.09524 | -4.5% | 0.4280% | 6.7% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05709 | 7.3% | 0.4175% | 6.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02516 | -15.2% | 0.3819% | 5.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00219 | 170.8% | -0.3738% | -5.8% |  |
| 2012-06-21 | THO@2004-01-02 | THO | 0.06931 | -5.4% | -0.3718% | -5.8% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05722 | -6.4% | -0.3653% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.87 | 0.91 |

## Trials

Trials in this window, every evaluation counted: **57,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
