# r2_xs23_ea_surprise_x_cgo__xlt_o30vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; own-scale SURP unless stated; held flat a .. a+30, inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.01 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.03 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 4.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 4.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.73 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.91 | 0.69 |
| residual Sharpe after momentum and reversal | 1.01 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.80 |
| rank IC x 100 | 0.30 | 0.35 |
| IC t-stat | 4.42 | 4.23 |
| P&L t-stat, gross, unsmoothed | 2.82 | 2.08 |
| Sharpe, gross, best-net half-life | 0.98 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.98 | **1.01** | 0.22 | -0.01 | 0.43 |
| unsmoothed (h0) | 0.91 | 0.87 | 0.18 | -0.02 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | 0.03 | 0.05 | -0.03 | -0.04 | 0.58 | 0.02 | 0.32 | 0.13 | -0.38 | -0.32 | -0.16 | -0.21 | 0.30 | 0.46 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.91 | -0.85% | 2.39% | 19.0% |
| 2 | -0.13 | 0.88 | -0.21% | 1.44% | 11.4% |
| 5 | 0.04 | 0.84 | 0.06% | 0.94% | 7.5% |
| 10 | 0.26 | 0.87 | 0.36% | 0.63% | 5.0% |
| 20 | 0.42 | 0.90 | 0.60% | 0.47% | 3.7% |
| 40 | 0.55 | 0.96 | 0.82% | 0.39% | 3.1% |
| 60 | 0.60 | 0.98 | 0.90% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.26 | 0.27 | 0.27 | 0.30 | 0.30 | 0.28 | 0.26 | 0.25 | 0.23 | 0.23 | 0.17 | 0.18 | 0.17 | 0.17 | 0.17 | 0.18 | 0.16 | 0.18 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.05 | -0.14 | -0.63 | 1.44 | 0.19 | -0.14 | -0.63 |
| 2014 | 0.20 | 1.71 | 1.11 | 2.10 | 0.25 | 1.71 | 1.11 |
| 2015 | 0.56 | 2.64 | 2.25 | 2.38 | 0.95 | 2.64 | 2.25 |
| 2016 | 0.36 | -1.37 | -1.76 | -1.14 | -2.78 | -1.37 | -1.76 |
| 2017 | 0.41 | 2.46 | 1.95 | 2.05 | 0.15 | 2.46 | 1.95 |
| 2018 | 0.35 | 1.79 | 1.32 | 0.74 | -0.75 | 1.79 | 1.32 |
| 2019 | -0.05 | -0.56 | -1.02 | -0.97 | -2.64 | -0.56 | -1.02 |
| 2020 | 0.24 | 0.31 | 0.01 | 0.18 | -0.84 | 0.31 | 0.01 |
| 2021 | 0.47 | 3.17 | 2.83 | 2.28 | 1.04 | 3.17 | 2.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.98

- Top 1% of name-days: -12% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.53% against 1.48%).
- Against the market: long side 1.37% a year (Sharpe 0.91), short side 0.09% (Sharpe 0.06; positive = its names lagged the market); long share 94%. Raw: long 7.66%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.27% | 0.40 | 0.25 |
| mid | 41% | 0.60% | 0.77 | 0.28 |
| high | 41% | 0.61% | 0.72 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MW@2004-01-02 | TLRD | 0.054% | 3.6% | 1585 |
| WAG@2004-01-02 | WBA | -0.051% | -3.4% | 2146 |
| STMP@2004-01-02 |  | 0.050% | 3.4% | 2078 |
| ESL@2004-01-02 |  | -0.049% | -3.3% | 1464 |
| VEEV@2013-10-16 | VEEV | 0.044% | 3.0% | 1786 |
| SJM@2004-01-02 | SJM | 0.043% | 2.9% | 2159 |
| ADM@2004-01-02 | ADM | -0.043% | -2.9% | 2159 |
| PKE@2004-01-02 | PKE | -0.039% | -2.7% | 67 |
| THO@2004-01-02 | THO | 0.038% | 2.6% | 2156 |
| TTWO@2004-01-02 | TTWO | -0.038% | -2.6% | 2159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07920 | -8.6% | -0.6784% | -4.6% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.10483 | 5.7% | 0.5968% | 4.0% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.12952 | 3.1% | 0.3963% | 2.7% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.10249 | -3.5% | -0.3547% | -2.4% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06297 | 5.6% | 0.3524% | 2.4% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.02953 | -11.2% | 0.3307% | 2.2% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.11201 | 2.6% | 0.2922% | 2.0% |  |
| 2013-06-17 | PEGA@2004-01-02 | PEGA | 0.08831 | 3.2% | 0.2830% | 1.9% |  |
| 2013-06-20 | COO@2004-01-02 | COO | 0.09760 | -2.8% | -0.2781% | -1.9% |  |
| 2013-06-27 | MW@2004-01-02 | MW | 0.09292 | 2.6% | 0.2396% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.91

- Top 1% of name-days: 49% of the gross P&L (21% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.86% against 1.75%).
- Against the market: long side 1.71% a year (Sharpe 0.83), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.03%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.38% | 0.37 | 0.24 |
| mid | 48% | 0.84% | 0.73 | 0.27 |
| high | 30% | 0.53% | 0.43 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.113% | 6.5% | 1012 |
| ATU@2004-01-02 | EPAC | -0.107% | -6.1% | 936 |
| NAV@2004-01-02 |  | 0.107% | 6.1% | 1023 |
| SJM@2004-01-02 | SJM | 0.088% | 5.1% | 1073 |
| KMX@2004-01-02 | KMX | 0.087% | 5.0% | 1012 |
| NX@2008-04-24 | NX | -0.084% | -4.8% | 947 |
| GME@2004-01-02 | GME | -0.084% | -4.8% | 931 |
| CMTL@2004-01-02 | CMTL | 0.082% | 4.7% | 975 |
| BOBE@2004-01-02 |  | 0.082% | 4.7% | 575 |
| VEEV@2013-10-16 | VEEV | 0.081% | 4.6% | 888 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.13679 | 5.7% | 0.7788% | 4.5% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07241 | -8.6% | -0.6203% | -3.5% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.02033 | 30.3% | 0.6155% | 3.5% |  |
| 2020-10-13 | GWRE@2012-01-25 | GWRE | 0.05138 | -8.7% | -0.4487% | -2.6% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03858 | -11.2% | 0.4320% | 2.5% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.12952 | 3.1% | 0.3963% | 2.3% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.01368 | 27.1% | 0.3715% | 2.1% |  |
| 2014-01-16 | HELE@2004-01-02 | HELE | -0.03906 | 9.3% | -0.3622% | -2.1% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.06297 | 5.6% | 0.3524% | 2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00366 | 92.7% | -0.3390% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.34 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **60,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
