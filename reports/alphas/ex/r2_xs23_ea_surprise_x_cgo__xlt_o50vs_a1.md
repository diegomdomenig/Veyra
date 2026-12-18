# r2_xs23_ea_surprise_x_cgo__xlt_o50vs_a1

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; own-scale SURP unless stated; held flat a+1 .. a+50 (catalogue entry row), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.89 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.94 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.32 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.66 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.77 | 0.58 |
| residual Sharpe after momentum and reversal | 0.89 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.72 |
| rank IC x 100 | 0.31 | 0.48 |
| IC t-stat | 4.32 | 5.02 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.69 |
| Sharpe, gross, best-net half-life | 0.89 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.89 | **0.89** | 0.22 | -0.01 | 0.42 |
| unsmoothed (h0) | 0.77 | 0.71 | 0.16 | -0.01 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | 0.03 | 0.05 | -0.03 | -0.04 | 0.58 | 0.02 | 0.32 | 0.14 | -0.38 | -0.32 | -0.15 | -0.21 | 0.31 | 0.46 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.77 | -0.51% | 1.36% | 10.8% |
| 2 | -0.05 | 0.77 | -0.06% | 0.88% | 7.0% |
| 5 | 0.12 | 0.75 | 0.17% | 0.63% | 5.0% |
| 10 | 0.23 | 0.74 | 0.32% | 0.49% | 3.9% |
| 20 | 0.35 | 0.79 | 0.51% | 0.42% | 3.3% |
| 40 | 0.48 | 0.86 | 0.72% | 0.36% | 2.9% |
| 60 | 0.53 | 0.89 | 0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.30 | 0.30 | 0.29 | 0.26 | 0.26 | 0.25 | 0.24 | 0.24 | 0.24 | 0.21 | 0.20 | 0.20 | 0.19 | 0.18 | 0.20 | 0.18 | 0.19 | 0.17 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.05 | -0.83 | -1.31 | 0.02 | -1.08 | -0.83 | -1.31 |
| 2014 | 0.22 | 1.77 | 1.20 | 0.94 | -0.88 | 1.77 | 1.20 |
| 2015 | 0.56 | 2.53 | 2.17 | 2.99 | 1.81 | 2.53 | 2.17 |
| 2016 | 0.22 | -1.43 | -1.80 | -1.43 | -2.70 | -1.43 | -1.80 |
| 2017 | 0.42 | 2.34 | 1.88 | 0.93 | -0.70 | 2.34 | 1.88 |
| 2018 | 0.34 | 1.87 | 1.41 | 0.73 | -0.57 | 1.87 | 1.41 |
| 2019 | -0.10 | -0.73 | -1.17 | -0.67 | -1.96 | -0.73 | -1.17 |
| 2020 | 0.27 | 0.24 | -0.05 | 0.92 | -0.01 | 0.24 | -0.05 |
| 2021 | 0.76 | 3.19 | 2.86 | 2.34 | 1.33 | 3.19 | 2.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.89

- Top 1% of name-days: -14% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.41% against 1.35%).
- Against the market: long side 1.24% a year (Sharpe 0.82), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 93%. Raw: long 7.48%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.35% | 0.50 | 0.25 |
| mid | 39% | 0.53% | 0.69 | 0.28 |
| high | 35% | 0.47% | 0.55 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTWO@2004-01-02 | TTWO | -0.063% | -4.7% | 2158 |
| ADM@2004-01-02 | ADM | -0.058% | -4.3% | 2158 |
| MW@2004-01-02 | TLRD | 0.052% | 3.9% | 1584 |
| STMP@2004-01-02 |  | 0.052% | 3.8% | 2077 |
| WAG@2004-01-02 | WBA | -0.048% | -3.5% | 2145 |
| ESL@2004-01-02 |  | -0.045% | -3.3% | 1463 |
| VEEV@2013-10-16 | VEEV | 0.044% | 3.3% | 1785 |
| ALOG@2004-01-02 |  | 0.039% | 2.9% | 1276 |
| SNX@2004-01-02 | SNX | 0.038% | 2.8% | 2143 |
| THO@2004-01-02 | THO | 0.037% | 2.7% | 2155 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07914 | -8.6% | -0.6779% | -5.0% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.09371 | 5.7% | 0.5335% | 3.9% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.11720 | -3.5% | -0.4056% | -3.0% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.12009 | 2.6% | 0.3132% | 2.3% |  |
| 2013-06-17 | PEGA@2004-01-02 | PEGA | 0.09727 | 3.2% | 0.3117% | 2.3% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.02694 | -11.2% | 0.3016% | 2.2% |  |
| 2013-06-20 | COO@2004-01-02 | COO | 0.10124 | -2.8% | -0.2884% | -2.1% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | -0.13115 | -1.8% | 0.2319% | 1.7% |  |
| 2013-06-27 | MW@2004-01-02 | MW | 0.08908 | 2.6% | 0.2297% | 1.7% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00242 | 82.2% | -0.1990% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: -41% of the gross P&L (15% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.18% against 1.07%).
- Against the market: long side 1.06% a year (Sharpe 0.66), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 7.30%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.11% | 0.16 | 0.24 |
| mid | 56% | 0.60% | 0.76 | 0.27 |
| high | 34% | 0.36% | 0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTWO@2004-01-02 | TTWO | -0.072% | -6.8% | 1671 |
| PKE@2004-01-02 | PKE | -0.049% | -4.6% | 50 |
| BOBE@2004-01-02 |  | 0.049% | 4.6% | 907 |
| VEEV@2013-10-16 | VEEV | 0.045% | 4.3% | 1419 |
| ATU@2004-01-02 | EPAC | -0.045% | -4.2% | 1506 |
| GME@2004-01-02 | GME | -0.044% | -4.1% | 1440 |
| ALOG@2004-01-02 |  | 0.044% | 4.1% | 1018 |
| WAG@2004-01-02 | WBA | -0.044% | -4.1% | 1689 |
| SONC@2004-01-02 |  | -0.041% | -3.8% | 1048 |
| NAV@2004-01-02 |  | 0.040% | 3.8% | 1635 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07367 | -8.6% | -0.6311% | -5.9% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.11085 | 5.7% | 0.6311% | 5.9% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03173 | -11.2% | 0.3552% | 3.3% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.09537 | -3.5% | -0.3301% | -3.1% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.12318 | 2.6% | 0.3213% | 3.0% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.13482 | -2.2% | -0.2985% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00203 | 134.8% | -0.2735% | -2.6% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.13723 | 1.8% | 0.2498% | 2.3% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.00586 | 41.7% | -0.2443% | -2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00193 | 120.1% | -0.2324% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.38 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **60,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
