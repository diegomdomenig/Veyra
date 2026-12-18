# r2_xs23_ea_surprise_x_cgo__xlt_inter_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; pure interaction with the clean CGO (as __xlt_inter) on own-scale SURP; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.80 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.79 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 14% / 12% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.83 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.37 | 0.46 |
| residual Sharpe after momentum and reversal | 0.80 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.85 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 2.28 | 2.66 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.34 |
| Sharpe, gross, best-net half-life | 0.76 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.29 |
| best-net half-life | 60 | 40 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.77 | **0.80** | -0.02 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.37 | 0.37 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | 0.01 | -0.05 | 0.03 | -0.05 | -0.06 | -0.04 | 0.03 | -0.04 | -0.05 | -0.01 | 0.04 | -0.00 | 0.00 | 0.02 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.37 | -1.16% | 1.36% | 10.8% |
| 2 | -0.60 | 0.44 | -0.62% | 0.87% | 6.9% |
| 5 | -0.38 | 0.46 | -0.38% | 0.63% | 5.0% |
| 10 | -0.15 | 0.57 | -0.15% | 0.50% | 4.0% |
| 20 | 0.06 | 0.70 | 0.06% | 0.42% | 3.4% |
| 40 | 0.18 | 0.77 | 0.18% | 0.37% | 2.9% |
| 60 | 0.19 | 0.76 | 0.19% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.08 | 0.07 | 0.08 | 0.08 | 0.05 | 0.06 | 0.04 | 0.06 | 0.07 | 0.05 | 0.04 | 0.07 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.16 | 2.90 | 2.52 | 1.64 | 0.86 | 2.96 | 2.60 |
| 2014 | 0.04 | -0.55 | -1.36 | 0.15 | -1.82 | -0.69 | -1.47 |
| 2015 | -0.01 | 1.02 | 0.22 | 1.76 | -0.07 | 0.96 | 0.18 |
| 2016 | -0.07 | 0.20 | -0.50 | -1.08 | -2.71 | 0.29 | -0.39 |
| 2017 | 0.18 | 0.79 | 0.03 | 1.05 | -0.81 | 0.62 | -0.11 |
| 2018 | 0.18 | 1.97 | 1.20 | -0.05 | -1.80 | 2.16 | 1.42 |
| 2019 | -0.06 | -0.18 | -0.86 | 0.18 | -1.61 | -0.15 | -0.82 |
| 2020 | 0.11 | -0.79 | -1.35 | -0.19 | -1.31 | -0.93 | -1.46 |
| 2021 | 0.46 | 1.58 | 1.03 | 0.06 | -1.36 | 1.58 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.77

- Top 1% of name-days: 84% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 0.77% against 0.76%).
- Against the market: long side 0.77% a year (Sharpe 0.57), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 6.99%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.07% | 0.12 | 0.25 |
| mid | 39% | 0.30% | 0.41 | 0.28 |
| high | 51% | 0.39% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.068% | 8.9% | 1276 |
| ATU@2004-01-02 | EPAC | 0.054% | 7.1% | 2150 |
| FIVN@2014-04-04 | FIVN | -0.053% | -7.0% | 1174 |
| TTWO@2004-01-02 | TTWO | -0.050% | -6.5% | 2158 |
| ADSK@2004-01-02 | ADSK | 0.041% | 5.3% | 2158 |
| VEEV@2013-10-16 | VEEV | 0.039% | 5.1% | 1284 |
| GRMN@2004-01-02 | GRMN | -0.038% | -5.0% | 2121 |
| RNG@2013-09-27 | RNG | -0.035% | -4.6% | 1304 |
| HPQ@2004-01-02 | HPQ | 0.033% | 4.4% | 2105 |
| TIBX@2004-01-02 |  | 0.031% | 4.1% | 386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | FO@2004-01-02 | BEAM | -0.10711 | -3.3% | 0.3539% | 4.6% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.03649 | -8.6% | -0.3126% | -4.1% |  |
| 2013-07-01 | ALOG@2004-01-02 | ALOG | -0.07087 | 3.8% | -0.2705% | -3.5% |  |
| 2013-06-11 | ALOG@2004-01-02 | ALOG | -0.14860 | -1.8% | 0.2655% | 3.5% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.04522 | 5.7% | 0.2574% | 3.4% |  |
| 2013-07-08 | ALOG@2004-01-02 | ALOG | -0.05361 | -4.7% | 0.2519% | 3.3% |  |
| 2013-06-13 | ADSK@2004-01-02 | ADSK | -0.09103 | 2.7% | -0.2476% | -3.2% |  |
| 2013-06-20 | ZQK@2004-01-02 | ZQK | 0.04982 | -4.6% | -0.2303% | -3.0% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | 0.03760 | 5.7% | 0.2143% | 2.8% |  |
| 2013-06-12 | FO@2004-01-02 | BEAM | -0.16279 | -1.3% | 0.2143% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 49% of the gross P&L (15% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.51% against 0.42%).
- Against the market: long side 0.65% a year (Sharpe 0.44), short side -0.22% (Sharpe -0.15; positive = its names lagged the market); long share 153%. Raw: long 6.88%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.11% | -0.16 | 0.25 |
| mid | 39% | 0.16% | 0.22 | 0.27 |
| high | 88% | 0.37% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.075% | 18.0% | 1038 |
| GME@2004-01-02 | GME | -0.072% | -17.2% | 1419 |
| TTWO@2004-01-02 | TTWO | -0.051% | -12.2% | 1704 |
| ACAT@2004-01-02 | ACAT | -0.042% | -10.0% | 709 |
| VEEV@2013-10-16 | VEEV | 0.038% | 9.2% | 1040 |
| BOBE@2004-01-02 |  | 0.036% | 8.5% | 926 |
| ADSK@2004-01-02 | ADSK | 0.035% | 8.4% | 1745 |
| JOYG@2004-01-02 |  | 0.035% | 8.3% | 792 |
| TSLA@2010-06-29 | TSLA | -0.035% | -8.3% | 1679 |
| SONC@2004-01-02 |  | -0.034% | -8.2% | 1069 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | LULU@2007-07-30 | LULU | -0.07470 | -5.2% | 0.3908% | 9.4% |  |
| 2013-06-13 | LULU@2007-07-30 | LULU | -0.09089 | 4.0% | -0.3590% | -8.6% |  |
| 2013-06-20 | JOYG@2004-01-02 | JOY | -0.09386 | -3.5% | 0.3261% | 7.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00218 | 134.8% | -0.2938% | -7.0% |  |
| 2013-06-11 | ALOG@2004-01-02 | ALOG | -0.15476 | -1.8% | 0.2765% | 6.6% |  |
| 2013-07-11 | LEN@2004-01-02 | LEN | -0.03043 | 8.3% | -0.2536% | -6.1% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00483 | 52.1% | -0.2519% | -6.0% |  |
| 2013-06-10 | ADSK@2004-01-02 | ADSK | -0.13024 | -1.9% | 0.2416% | 5.8% |  |
| 2013-06-27 | ATU@2004-01-02 | ATU | 0.08061 | 2.9% | 0.2297% | 5.5% |  |
| 2013-06-11 | ADSK@2004-01-02 | ADSK | -0.12815 | -1.8% | 0.2280% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.11 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **59,838**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
