# r2_xs23_ea_surprise_x_cgo__xlt_add_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; zs(own-scale SURP) + zs(OW38 main score) among the live release names; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.90 |
| IC t-stat (Newey-West, 10 lags) | 5.11 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 5.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 0.71 |
| residual Sharpe after momentum and reversal | 1.02 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.77 |
| rank IC x 100 | 0.37 | 0.52 |
| IC t-stat | 5.11 | 5.44 |
| P&L t-stat, gross, unsmoothed | 3.16 | 2.11 |
| Sharpe, gross, best-net half-life | 0.77 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.27 |
| best-net half-life | 60 | 40 |
| style R² | 0.43 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.02** | 0.16 | -0.01 | 0.26 |
| unsmoothed (h0) | 1.04 | 1.02 | 0.16 | -0.01 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.01 | 0.08 | -0.05 | -0.07 | 0.54 | 0.03 | 0.31 | 0.13 | -0.39 | -0.31 | -0.13 | -0.21 | 0.26 | 0.43 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 1.04 | -0.07% | 1.31% | 10.4% |
| 2 | 0.08 | 0.88 | 0.11% | 0.85% | 6.7% |
| 5 | 0.16 | 0.77 | 0.21% | 0.61% | 4.8% |
| 10 | 0.22 | 0.71 | 0.30% | 0.47% | 3.7% |
| 20 | 0.29 | 0.72 | 0.42% | 0.40% | 3.2% |
| 40 | 0.38 | 0.76 | 0.55% | 0.35% | 2.8% |
| 60 | 0.41 | 0.77 | 0.60% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.34 | 0.36 | 0.35 | 0.34 | 0.34 | 0.33 | 0.33 | 0.34 | 0.33 | 0.31 | 0.32 | 0.28 | 0.28 | 0.27 | 0.29 | 0.30 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.05 | 0.02 | -0.95 | 0.02 | -0.95 | -2.13 | -2.56 |
| 2014 | 0.18 | 2.23 | 0.55 | 2.23 | 0.55 | 2.20 | 1.66 |
| 2015 | 0.79 | 3.28 | 2.04 | 3.28 | 2.04 | 2.40 | 2.01 |
| 2016 | 0.29 | -0.01 | -1.32 | -0.01 | -1.32 | -0.93 | -1.33 |
| 2017 | 0.40 | 1.16 | -0.39 | 1.16 | -0.39 | 2.22 | 1.74 |
| 2018 | 0.42 | 0.87 | -0.40 | 0.87 | -0.40 | 1.03 | 0.59 |
| 2019 | 0.04 | -0.69 | -1.97 | -0.69 | -1.97 | 0.05 | -0.37 |
| 2020 | 0.20 | 0.64 | -0.20 | 0.64 | -0.20 | 0.25 | -0.04 |
| 2021 | 0.83 | 2.64 | 1.66 | 2.64 | 1.66 | 2.65 | 2.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: -39% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.49% against 1.46%).
- Against the market: long side 1.21% a year (Sharpe 0.91), short side 0.24% (Sharpe 0.17; positive = its names lagged the market); long share 83%. Raw: long 7.45%, short -5.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.24% | 0.31 | 0.26 |
| mid | 49% | 0.72% | 0.91 | 0.27 |
| high | 34% | 0.50% | 0.58 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SONC@2004-01-02 |  | -0.055% | -3.7% | 1069 |
| BOBE@2004-01-02 |  | 0.052% | 3.6% | 926 |
| ALOG@2004-01-02 |  | -0.048% | -3.3% | 1038 |
| NAV@2004-01-02 |  | 0.047% | 3.2% | 1668 |
| PKE@2004-01-02 | PKE | -0.044% | -3.0% | 52 |
| ADM@2004-01-02 | ADM | -0.044% | -3.0% | 1755 |
| ACAT@2004-01-02 | ACAT | -0.042% | -2.9% | 709 |
| SM@2004-01-02 | SM | 0.039% | 2.7% | 1487 |
| HPQ@2004-01-02 | HPQ | -0.039% | -2.6% | 1708 |
| ADS@2004-01-02 | ADS | 0.038% | 2.6% | 1671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.07626 | 5.7% | 0.4341% | 3.0% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | -0.06381 | -5.1% | 0.3279% | 2.2% |  |
| 2013-06-24 | TIBX@2004-01-02 | TIBX | -0.07585 | -3.7% | 0.2813% | 1.9% |  |
| 2013-06-13 | TITN@2007-12-06 | TITN | 0.09165 | 2.8% | 0.2604% | 1.8% |  |
| 2013-06-13 | LULU@2007-07-30 | LULU | 0.06032 | 4.0% | 0.2383% | 1.6% |  |
| 2013-06-10 | CIEN@2004-01-02 | CIEN | 0.11047 | 2.1% | 0.2349% | 1.6% |  |
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.04384 | -5.2% | -0.2294% | -1.6% |  |
| 2013-06-20 | JOYG@2004-01-02 | JOY | 0.06318 | -3.5% | -0.2195% | -1.5% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.00490 | 41.7% | -0.2042% | -1.4% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00390 | 52.1% | 0.2032% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.37 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **59,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
