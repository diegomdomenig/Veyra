# r2_xs23_ea_surprise_x_cgo__xlt_o40vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; own-scale SURP unless stated; held flat a .. a+40, inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.96 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.99 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.83 |
| IC t-stat (Newey-West, 10 lags) | 4.72 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 5.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.70 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.92 | 0.68 |
| residual Sharpe after momentum and reversal | 0.96 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.77 |
| rank IC x 100 | 0.34 | 0.46 |
| IC t-stat | 4.72 | 5.14 |
| P&L t-stat, gross, unsmoothed | 2.84 | 2.05 |
| Sharpe, gross, best-net half-life | 0.95 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.95 | **0.96** | 0.22 | -0.01 | 0.42 |
| unsmoothed (h0) | 0.92 | 0.88 | 0.17 | -0.02 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | 0.03 | 0.05 | -0.03 | -0.04 | 0.58 | 0.02 | 0.32 | 0.14 | -0.38 | -0.32 | -0.15 | -0.21 | 0.30 | 0.46 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.92 | -0.51% | 1.78% | 14.2% |
| 2 | -0.19 | 0.73 | -0.28% | 1.12% | 8.9% |
| 5 | 0.06 | 0.77 | 0.08% | 0.76% | 6.1% |
| 10 | 0.25 | 0.81 | 0.34% | 0.55% | 4.4% |
| 20 | 0.39 | 0.85 | 0.56% | 0.44% | 3.5% |
| 40 | 0.52 | 0.92 | 0.78% | 0.37% | 3.0% |
| 60 | 0.58 | 0.95 | 0.87% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.28 | 0.27 | 0.26 | 0.26 | 0.26 | 0.25 | 0.27 | 0.24 | 0.22 | 0.24 | 0.21 | 0.20 | 0.19 | 0.19 | 0.17 | 0.19 | 0.18 | 0.17 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.12 | -0.24 | -0.72 | 1.48 | 0.42 | -0.24 | -0.72 |
| 2014 | 0.26 | 1.74 | 1.16 | 1.28 | -0.46 | 1.74 | 1.16 |
| 2015 | 0.58 | 2.58 | 2.21 | 2.80 | 1.46 | 2.58 | 2.21 |
| 2016 | 0.28 | -1.39 | -1.77 | -0.74 | -2.29 | -1.39 | -1.77 |
| 2017 | 0.41 | 2.37 | 1.89 | 2.02 | 0.32 | 2.37 | 1.89 |
| 2018 | 0.36 | 1.82 | 1.35 | 0.44 | -1.01 | 1.82 | 1.35 |
| 2019 | -0.01 | -0.70 | -1.14 | -0.17 | -1.64 | -0.70 | -1.14 |
| 2020 | 0.28 | 0.27 | -0.03 | 0.09 | -0.86 | 0.27 | -0.03 |
| 2021 | 0.64 | 3.17 | 2.84 | 1.94 | 0.85 | 3.17 | 2.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.95

- Top 1% of name-days: -7% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.49% against 1.43%).
- Against the market: long side 1.31% a year (Sharpe 0.87), short side 0.11% (Sharpe 0.08; positive = its names lagged the market); long share 92%. Raw: long 7.60%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.30% | 0.44 | 0.25 |
| mid | 40% | 0.58% | 0.74 | 0.28 |
| high | 39% | 0.56% | 0.65 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.061% | -4.3% | 2159 |
| STMP@2004-01-02 |  | 0.050% | 3.5% | 2078 |
| SJM@2004-01-02 | SJM | 0.050% | 3.5% | 2159 |
| WAG@2004-01-02 | WBA | -0.047% | -3.3% | 2146 |
| MW@2004-01-02 | TLRD | 0.047% | 3.3% | 1585 |
| ESL@2004-01-02 |  | -0.045% | -3.2% | 1464 |
| VEEV@2013-10-16 | VEEV | 0.044% | 3.0% | 1786 |
| PKE@2004-01-02 | PKE | -0.037% | -2.6% | 67 |
| SONC@2004-01-02 |  | -0.036% | -2.5% | 1390 |
| THO@2004-01-02 | THO | 0.036% | 2.5% | 2156 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07920 | -8.6% | -0.6785% | -4.7% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.09480 | 5.7% | 0.5397% | 3.8% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.12952 | 3.1% | 0.3963% | 2.8% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.10263 | -3.5% | -0.3552% | -2.5% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06297 | 5.6% | 0.3524% | 2.5% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.02708 | -11.2% | 0.3032% | 2.1% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.11202 | 2.6% | 0.2922% | 2.0% |  |
| 2013-06-17 | PEGA@2004-01-02 | PEGA | 0.08855 | 3.2% | 0.2837% | 2.0% |  |
| 2013-06-20 | COO@2004-01-02 | COO | 0.09512 | -2.8% | -0.2710% | -1.9% |  |
| 2013-06-27 | MW@2004-01-02 | MW | 0.08419 | 2.6% | 0.2170% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 4% of the gross P&L (17% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.61% against 1.49%).
- Against the market: long side 1.41% a year (Sharpe 0.80), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 96%. Raw: long 7.71%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.31% | 0.37 | 0.24 |
| mid | 26% | 0.39% | 0.42 | 0.27 |
| high | 53% | 0.79% | 0.80 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.084% | -5.7% | 1227 |
| SIG@2004-11-16 | SIG | 0.070% | 4.7% | 1330 |
| BOBE@2004-01-02 |  | 0.069% | 4.6% | 756 |
| SONC@2004-01-02 |  | -0.066% | -4.4% | 861 |
| NAV@2004-01-02 |  | 0.064% | 4.3% | 1350 |
| PKE@2004-01-02 | PKE | -0.056% | -3.8% | 42 |
| ATU@2004-01-02 | EPAC | -0.055% | -3.7% | 1237 |
| VEEV@2013-10-16 | VEEV | 0.055% | 3.7% | 1168 |
| CMTL@2004-01-02 | CMTL | 0.052% | 3.5% | 1285 |
| WDAY@2012-10-12 | WDAY | 0.052% | 3.5% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.11151 | 5.7% | 0.6348% | 4.3% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07241 | -8.6% | -0.6203% | -4.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00486 | 82.2% | -0.3993% | -2.7% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.12952 | 3.1% | 0.3963% | 2.7% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03159 | -11.2% | 0.3537% | 2.4% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06297 | 5.6% | 0.3524% | 2.4% |  |
| 2014-10-06 | CFN@2009-09-01 | CFN | 0.01501 | 22.9% | 0.3440% | 2.3% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.00957 | 30.3% | 0.2899% | 1.9% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.11876 | -2.2% | -0.2629% | -1.8% |  |
| 2016-10-06 | ICUI@2004-01-02 | ICUI | 0.01722 | 14.9% | 0.2560% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.42 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **60,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
