# r2_xs23_ea_surprise_x_cgo__match

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; SURP on matched releases only (m = 1); decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 18% / 20% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.42% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.71% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | -0.02 |
| residual Sharpe after momentum and reversal | 0.52 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.44 |
| rank IC x 100 | 0.27 | 0.38 |
| IC t-stat | 3.30 | 3.50 |
| P&L t-stat, gross, unsmoothed | 0.30 | -0.05 |
| Sharpe, gross, best-net half-life | 0.60 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.52** | 0.61 | -0.01 | 0.67 |
| unsmoothed (h0) | 0.10 | -0.21 | 0.52 | -0.04 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.18 | 0.11 | 0.02 | -0.04 | 0.01 | 0.76 | 0.01 | 0.44 | 0.15 | -0.37 | -0.37 | -0.22 | -0.27 | 0.32 | 0.68 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.10 | -1.53% | 1.61% | 12.8% |
| 2 | -0.24 | 0.17 | -0.75% | 1.05% | 8.4% |
| 5 | -0.04 | 0.28 | -0.12% | 0.77% | 6.1% |
| 10 | 0.12 | 0.38 | 0.38% | 0.59% | 4.7% |
| 20 | 0.25 | 0.47 | 0.84% | 0.47% | 3.7% |
| 40 | 0.37 | 0.55 | 1.24% | 0.39% | 3.1% |
| 60 | 0.42 | 0.60 | 1.42% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.25 | 0.25 | 0.23 | 0.26 | 0.25 | 0.25 | 0.25 | 0.24 | 0.25 | 0.23 | 0.23 | 0.25 | 0.24 | 0.25 | 0.26 | 0.27 | 0.25 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.07 | -0.21 | -0.48 | -0.80 | -0.07 | -0.21 |
| 2013 | 0.14 | 0.48 | 0.19 | 0.53 | -0.31 | 0.48 | 0.19 |
| 2014 | 0.13 | 1.96 | 1.63 | 0.23 | -0.83 | 1.96 | 1.63 |
| 2015 | 0.51 | 1.69 | 1.53 | 1.30 | 0.75 | 1.69 | 1.53 |
| 2016 | 0.19 | -1.62 | -1.79 | -2.50 | -3.20 | -1.62 | -1.79 |
| 2017 | 0.32 | 1.70 | 1.48 | 0.34 | -0.44 | 1.70 | 1.48 |
| 2018 | 0.35 | 1.35 | 1.14 | 0.71 | -0.06 | 1.35 | 1.14 |
| 2019 | 0.02 | -0.20 | -0.38 | -0.74 | -1.30 | -0.20 | -0.38 |
| 2020 | 0.32 | 0.54 | 0.42 | 0.30 | -0.08 | 0.54 | 0.42 |
| 2021 | 0.55 | 1.63 | 1.41 | 1.64 | 0.87 | 1.63 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: -62% of the gross P&L (18% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.19% against 2.02%).
- Against the market: long side 1.30% a year (Sharpe 0.64), short side 0.71% (Sharpe 0.39; positive = its names lagged the market); long share 65%. Raw: long 9.05%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.36% | 0.23 | 0.32 |
| mid | 58% | 1.18% | 0.70 | 0.32 |
| high | 24% | 0.48% | 0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | 0.077% | 3.8% | 431 |
| NAV@2004-01-02 |  | 0.075% | 3.7% | 2300 |
| FIVN@2014-04-04 | FIVN | 0.069% | 3.4% | 1298 |
| SHOP@2015-05-21 | SHOP | 0.067% | 3.3% | 1407 |
| STMP@2004-01-02 |  | 0.066% | 3.3% | 2331 |
| CMN@2004-01-02 |  | -0.063% | -3.1% | 2279 |
| HUBS@2014-10-09 | HUBS | 0.062% | 3.1% | 1574 |
| WAG@2004-01-02 | WBA | -0.060% | -3.0% | 2399 |
| CASY@2004-01-02 | CASY | 0.058% | 2.9% | 2403 |
| COUP@2016-10-06 | COUP | 0.056% | 2.8% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.12934 | 7.3% | -0.9477% | -4.7% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.06071 | -15.2% | 0.9215% | 4.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.11512 | 7.6% | -0.8770% | -4.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.07436 | 11.0% | -0.8175% | -4.1% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.12799 | -5.5% | 0.7081% | 3.5% |  |
| 2012-06-21 | THO@2004-01-02 | THO | 0.12790 | -5.4% | -0.6861% | -3.4% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.09173 | -6.8% | 0.6238% | 3.1% |  |
| 2012-06-13 | NAV@2004-01-02 | NAV | -0.12745 | -4.5% | 0.5727% | 2.8% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.08189 | -6.0% | 0.4940% | 2.5% |  |
| 2012-06-18 | NAV@2004-01-02 | NAV | -0.10405 | -4.5% | 0.4690% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -842% of the gross P&L (16% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.51% against 0.32%).
- Against the market: long side 0.85% a year (Sharpe 0.39), short side -0.56% (Sharpe -0.30; positive = its names lagged the market); long share 294%. Raw: long 8.62%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -76% | -0.24% | -0.16 | 0.30 |
| mid | 152% | 0.48% | 0.29 | 0.31 |
| high | 25% | 0.08% | 0.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 | NAV | 0.096% | 30.5% | 949 |
| BE@2018-07-25 | BE | -0.078% | -24.7% | 188 |
| CASY@2004-01-02 | CASY | 0.070% | 22.1% | 999 |
| BTE@2006-03-27 | BTE | 0.070% | 22.1% | 278 |
| TDSC@2004-01-02 | DDD | 0.069% | 21.9% | 1059 |
| ONCE@2015-01-30 | ONCE | -0.066% | -20.9% | 350 |
| ACAT@2004-01-02 | ACAT | -0.061% | -19.1% | 395 |
| PKE@2004-01-02 | PKE | 0.058% | 18.4% | 132 |
| TITN@2007-12-06 | TITN | 0.057% | 18.2% | 452 |
| INSM@2004-01-02 | INSM | -0.053% | -16.6% | 880 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.12974 | 7.3% | -0.9507% | -30.1% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.12799 | -5.5% | 0.7081% | 22.4% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04606 | -15.2% | 0.6991% | 22.1% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.08287 | 7.6% | -0.6313% | -20.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00493 | 120.1% | -0.5925% | -18.7% |  |
| 2012-06-13 | NAV@2004-01-02 | NAV | -0.12717 | -4.5% | 0.5715% | 18.1% |  |
| 2012-06-21 | THO@2004-01-02 | THO | 0.10558 | -5.4% | -0.5663% | -17.9% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04864 | 11.0% | -0.5347% | -16.9% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.06499 | 7.3% | 0.4752% | 15.0% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06847 | -6.8% | 0.4657% | 14.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.39 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **56,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
