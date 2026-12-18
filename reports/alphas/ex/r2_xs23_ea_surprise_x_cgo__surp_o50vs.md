# r2_xs23_ea_surprise_x_cgo__surp_o50vs

Control: own-scale SURP alone; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -103% / 14% / -34% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 5.93 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 5.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.55 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.72 | 0.50 |
| residual Sharpe after momentum and reversal | 0.68 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.62 |
| rank IC x 100 | 0.46 | 0.55 |
| IC t-stat | 5.93 | 5.86 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.50 |
| Sharpe, gross, best-net half-life | 0.66 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.68** | 0.19 | -0.02 | 0.36 |
| unsmoothed (h0) | 0.72 | 0.68 | 0.19 | -0.02 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | 0.07 | 0.06 | -0.05 | 0.04 | 0.64 | 0.02 | 0.33 | 0.14 | -0.35 | -0.31 | -0.20 | -0.20 | 0.35 | 0.51 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.72 | -0.47% | 1.32% | 10.4% |
| 2 | -0.13 | 0.63 | -0.18% | 0.85% | 6.8% |
| 5 | 0.00 | 0.59 | 0.00% | 0.62% | 4.9% |
| 10 | 0.05 | 0.52 | 0.07% | 0.49% | 3.9% |
| 20 | 0.13 | 0.53 | 0.21% | 0.42% | 3.3% |
| 40 | 0.26 | 0.61 | 0.44% | 0.37% | 2.9% |
| 60 | 0.33 | 0.66 | 0.57% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.44 | 0.43 | 0.43 | 0.43 | 0.44 | 0.44 | 0.41 | 0.41 | 0.40 | 0.40 | 0.38 | 0.36 | 0.36 | 0.35 | 0.34 | 0.35 | 0.33 | 0.34 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.25 | 0.65 | -0.29 | 0.65 | -0.29 | -0.80 | -1.27 |
| 2014 | 0.34 | 0.85 | -0.88 | 0.85 | -0.88 | 1.68 | 1.10 |
| 2015 | 0.82 | 2.72 | 1.62 | 2.72 | 1.62 | 2.19 | 1.86 |
| 2016 | 0.37 | -1.46 | -2.72 | -1.46 | -2.72 | -1.85 | -2.18 |
| 2017 | 0.63 | 1.37 | -0.03 | 1.37 | -0.03 | 2.06 | 1.66 |
| 2018 | 0.44 | 1.03 | -0.24 | 1.03 | -0.24 | 1.66 | 1.26 |
| 2019 | -0.10 | -1.10 | -2.27 | -1.10 | -2.27 | -0.97 | -1.34 |
| 2020 | 0.44 | 0.61 | -0.18 | 0.61 | -0.18 | 0.51 | 0.28 |
| 2021 | 0.89 | 2.12 | 1.10 | 2.12 | 1.10 | 2.67 | 2.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -103% of the gross P&L (14% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.20% against 1.06%).
- Against the market: long side 1.01% a year (Sharpe 0.67), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 7.30%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.15% | 0.21 | 0.25 |
| mid | 39% | 0.42% | 0.55 | 0.28 |
| high | 46% | 0.49% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.061% | -5.8% | 1470 |
| ATU@2004-01-02 | EPAC | -0.058% | -5.5% | 1537 |
| BOBE@2004-01-02 |  | 0.053% | 5.0% | 926 |
| SONC@2004-01-02 |  | -0.053% | -5.0% | 1069 |
| PKE@2004-01-02 | PKE | -0.047% | -4.5% | 52 |
| ADM@2004-01-02 | ADM | -0.043% | -4.0% | 1756 |
| JOYG@2004-01-02 |  | -0.040% | -3.8% | 792 |
| ESL@2004-01-02 |  | -0.039% | -3.6% | 1103 |
| INTU@2004-01-02 | INTU | -0.034% | -3.2% | 1660 |
| ACAT@2004-01-02 | ACAT | -0.034% | -3.2% | 709 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-25 | MW@2004-01-02 | MW | 0.08600 | 5.7% | 0.4896% | 4.6% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.04744 | -8.6% | -0.4064% | -3.8% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03279 | -11.2% | 0.3671% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00253 | 134.8% | -0.3414% | -3.2% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.05681 | 5.6% | 0.3180% | 3.0% |  |
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.05379 | -5.2% | -0.2815% | -2.7% |  |
| 2013-06-20 | JOYG@2004-01-02 | JOY | 0.08012 | -3.5% | -0.2784% | -2.6% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.08197 | 3.1% | 0.2508% | 2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00254 | 92.7% | -0.2355% | -2.2% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.00526 | 41.7% | -0.2192% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.53 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **59,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
