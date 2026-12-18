# r2_xs23_ea_surprise_x_cgo__xlt_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; own-scale SURP; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.13 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 15% / -12% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 4.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 5.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.74 |
| residual Sharpe after momentum and reversal | 1.01 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.85 |
| rank IC x 100 | 0.34 | 0.50 |
| IC t-stat | 4.78 | 5.30 |
| P&L t-stat, gross, unsmoothed | 3.02 | 2.15 |
| Sharpe, gross, best-net half-life | 0.94 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **1.01** | 0.17 | -0.02 | 0.29 |
| unsmoothed (h0) | 1.02 | 1.01 | 0.17 | -0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | 0.03 | 0.05 | -0.03 | -0.04 | 0.58 | 0.02 | 0.32 | 0.14 | -0.38 | -0.32 | -0.15 | -0.21 | 0.30 | 0.46 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 1.02 | -0.10% | 1.33% | 10.5% |
| 2 | 0.10 | 0.90 | 0.14% | 0.85% | 6.8% |
| 5 | 0.22 | 0.84 | 0.30% | 0.62% | 4.9% |
| 10 | 0.30 | 0.81 | 0.42% | 0.49% | 3.9% |
| 20 | 0.41 | 0.84 | 0.60% | 0.41% | 3.3% |
| 40 | 0.53 | 0.91 | 0.80% | 0.36% | 2.9% |
| 60 | 0.58 | 0.94 | 0.88% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.32 | 0.30 | 0.30 | 0.28 | 0.28 | 0.26 | 0.25 | 0.25 | 0.23 | 0.23 | 0.21 | 0.21 | 0.20 | 0.19 | 0.19 | 0.20 | 0.19 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.05 | 1.14 | 0.15 | 1.14 | 0.15 | -0.19 | -0.66 |
| 2014 | 0.23 | 1.75 | -0.01 | 1.75 | -0.01 | 1.77 | 1.21 |
| 2015 | 0.63 | 3.38 | 2.24 | 3.38 | 2.24 | 2.54 | 2.18 |
| 2016 | 0.28 | -0.88 | -2.15 | -0.88 | -2.15 | -1.44 | -1.80 |
| 2017 | 0.46 | 1.63 | 0.03 | 1.63 | 0.03 | 2.35 | 1.89 |
| 2018 | 0.34 | 0.88 | -0.37 | 0.88 | -0.37 | 1.87 | 1.41 |
| 2019 | -0.13 | -0.92 | -2.20 | -0.92 | -2.20 | -0.73 | -1.17 |
| 2020 | 0.27 | 0.46 | -0.42 | 0.46 | -0.42 | 0.23 | -0.07 |
| 2021 | 0.78 | 2.47 | 1.51 | 2.47 | 1.51 | 3.19 | 2.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: -15% of the gross P&L (15% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 1.56% against 1.44%).
- Against the market: long side 1.26% a year (Sharpe 0.78), short side 0.16% (Sharpe 0.11; positive = its names lagged the market); long share 89%. Raw: long 7.55%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.15% | 0.21 | 0.24 |
| mid | 43% | 0.62% | 0.79 | 0.27 |
| high | 46% | 0.67% | 0.79 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SONC@2004-01-02 |  | -0.063% | -4.4% | 1069 |
| BOBE@2004-01-02 |  | 0.060% | 4.2% | 926 |
| PKE@2004-01-02 | PKE | -0.055% | -3.8% | 52 |
| GME@2004-01-02 | GME | -0.045% | -3.1% | 1470 |
| ACAT@2004-01-02 | ACAT | -0.044% | -3.0% | 709 |
| VEEV@2013-10-16 | VEEV | 0.041% | 2.9% | 1448 |
| RE@2004-01-02 | RE | 0.041% | 2.9% | 1727 |
| WAG@2004-01-02 | WBA | -0.040% | -2.8% | 1723 |
| ATU@2004-01-02 | EPAC | -0.039% | -2.7% | 1537 |
| ADM@2004-01-02 | ADM | -0.036% | -2.5% | 1756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.11085 | 5.7% | 0.6311% | 4.4% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07241 | -8.6% | -0.6203% | -4.3% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.12952 | 3.1% | 0.3963% | 2.8% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03162 | -11.2% | 0.3540% | 2.5% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06297 | 5.6% | 0.3524% | 2.5% |  |
| 2013-06-20 | MW@2004-01-02 | MW | 0.11798 | -2.2% | -0.2612% | -1.8% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.13723 | 1.8% | 0.2498% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00185 | 134.8% | -0.2494% | -1.7% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.09207 | 2.6% | 0.2402% | 1.7% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.00557 | 41.7% | -0.2321% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.38 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **59,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
