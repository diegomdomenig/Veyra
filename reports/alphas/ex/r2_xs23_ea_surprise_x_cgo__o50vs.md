# r2_xs23_ea_surprise_x_cgo__o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; own-scale SURP; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing (EA1/EA4's levers).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.60 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 14% / 10% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 5.50 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 5.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.60 | 0.30 |
| residual Sharpe after momentum and reversal | 0.60 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.44 |
| rank IC x 100 | 0.52 | 0.68 |
| IC t-stat | 5.50 | 5.52 |
| P&L t-stat, gross, unsmoothed | 1.86 | 0.92 |
| Sharpe, gross, best-net half-life | 0.64 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.60** | 0.48 | -0.01 | 0.69 |
| unsmoothed (h0) | 0.60 | 0.55 | 0.41 | -0.02 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.13 | 0.07 | -0.06 | 0.02 | 0.76 | -0.00 | 0.46 | 0.14 | -0.41 | -0.38 | -0.26 | -0.27 | 0.38 | 0.72 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.60 | -0.15% | 1.32% | 10.5% |
| 2 | 0.07 | 0.54 | 0.15% | 0.85% | 6.8% |
| 5 | 0.15 | 0.51 | 0.33% | 0.62% | 4.9% |
| 10 | 0.18 | 0.48 | 0.44% | 0.49% | 3.9% |
| 20 | 0.25 | 0.50 | 0.62% | 0.41% | 3.3% |
| 40 | 0.36 | 0.58 | 0.93% | 0.36% | 2.9% |
| 60 | 0.43 | 0.64 | 1.12% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.50 | 0.48 | 0.47 | 0.47 | 0.48 | 0.47 | 0.44 | 0.45 | 0.43 | 0.44 | 0.39 | 0.38 | 0.38 | 0.36 | 0.36 | 0.36 | 0.37 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.10 | -0.49 | -0.89 | 0.99 | 0.15 | -0.49 | -0.89 |
| 2014 | 0.27 | 1.40 | 0.92 | 1.07 | -0.36 | 1.40 | 0.92 |
| 2015 | 0.86 | 2.15 | 1.92 | 2.16 | 1.45 | 2.15 | 1.92 |
| 2016 | 0.40 | -1.58 | -1.81 | -1.43 | -2.29 | -1.58 | -1.81 |
| 2017 | 0.86 | 2.25 | 1.96 | 1.53 | 0.53 | 2.25 | 1.96 |
| 2018 | 0.54 | 1.35 | 1.08 | 0.97 | 0.11 | 1.35 | 1.08 |
| 2019 | 0.07 | -0.47 | -0.70 | -0.65 | -1.37 | -0.47 | -0.70 |
| 2020 | 0.51 | 0.61 | 0.47 | 0.47 | 0.07 | 0.61 | 0.47 |
| 2021 | 0.90 | 1.72 | 1.50 | 1.45 | 0.72 | 1.72 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: -63% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.77% against 1.67%).
- Against the market: long side 1.48% a year (Sharpe 0.74), short side 0.17% (Sharpe 0.11; positive = its names lagged the market); long share 90%. Raw: long 7.78%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.50% | 0.58 | 0.25 |
| mid | 36% | 0.60% | 0.55 | 0.28 |
| high | 34% | 0.57% | 0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.093% | -5.6% | 2159 |
| FIVN@2014-04-04 | FIVN | 0.063% | 3.8% | 1299 |
| HUBS@2014-10-09 | HUBS | 0.055% | 3.3% | 1549 |
| ESL@2004-01-02 |  | -0.049% | -2.9% | 1464 |
| VEEV@2013-10-16 | VEEV | 0.049% | 2.9% | 1786 |
| SHOP@2015-05-21 | SHOP | 0.048% | 2.8% | 1176 |
| MW@2004-01-02 | TLRD | 0.047% | 2.8% | 1585 |
| STMP@2004-01-02 |  | 0.046% | 2.7% | 2078 |
| GME@2004-01-02 | GME | -0.039% | -2.3% | 1873 |
| BOBE@2004-01-02 |  | 0.038% | 2.3% | 1160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.08155 | -8.6% | -0.6986% | -4.2% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.10037 | 5.7% | 0.5714% | 3.4% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06255 | 5.6% | 0.3501% | 2.1% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.02909 | -11.2% | 0.3258% | 1.9% |  |
| 2013-06-20 | COO@2004-01-02 | COO | 0.09112 | -2.8% | -0.2596% | -1.6% |  |
| 2013-06-20 | FO@2004-01-02 | BEAM | 0.07660 | -3.3% | -0.2531% | -1.5% |  |
| 2013-06-13 | ADM@2004-01-02 | ADM | -0.16522 | 1.5% | -0.2512% | -1.5% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.07983 | 3.1% | 0.2442% | 1.5% |  |
| 2013-06-27 | MW@2004-01-02 | MW | 0.08898 | 2.6% | 0.2294% | 1.4% |  |
| 2013-06-10 | TTWO@2004-01-02 | TTWO | 0.08269 | -2.6% | -0.2143% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: -90% of the gross P&L (15% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.54% against 1.38%).
- Against the market: long side 1.30% a year (Sharpe 0.66), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 96%. Raw: long 7.60%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.32% | 0.38 | 0.24 |
| mid | 36% | 0.50% | 0.50 | 0.27 |
| high | 41% | 0.56% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -5.0% | 1470 |
| BOBE@2004-01-02 |  | 0.065% | 4.7% | 926 |
| SONC@2004-01-02 |  | -0.059% | -4.3% | 1069 |
| ADM@2004-01-02 | ADM | -0.056% | -4.1% | 1756 |
| PKE@2004-01-02 | PKE | -0.053% | -3.9% | 52 |
| ATU@2004-01-02 | EPAC | -0.052% | -3.8% | 1537 |
| ACAT@2004-01-02 | ACAT | -0.041% | -2.9% | 709 |
| BBBY@2004-01-02 | BBBY | -0.037% | -2.7% | 1711 |
| VEEV@2013-10-16 | VEEV | 0.036% | 2.6% | 1448 |
| TDSC@2004-01-02 | DDD | 0.036% | 2.6% | 1599 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.11752 | 5.7% | 0.6691% | 4.8% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07132 | -8.6% | -0.6110% | -4.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00282 | 134.8% | -0.3807% | -2.8% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03241 | -11.2% | 0.3629% | 2.6% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06255 | 5.6% | 0.3501% | 2.5% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.12333 | -2.2% | -0.2730% | -2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00290 | 92.7% | -0.2687% | -1.9% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.13895 | 1.8% | 0.2530% | 1.8% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.07983 | 3.1% | 0.2442% | 1.8% |  |
| 2013-06-24 | DBRN@2004-01-02 | ASNA | -0.11706 | -2.1% | 0.2416% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.61 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **59,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
