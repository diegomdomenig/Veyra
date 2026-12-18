# r2_xs23_ea_surprise_x_cgo__xlt_o50vs_rank

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; own-scale SURP unless stated; held flat a .. a+50, inverse-volatility sizing, rank transform.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 12% / -9% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.54 |
| IC t-stat (Newey-West, 10 lags) | 6.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 6.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.70 |
| residual Sharpe after momentum and reversal | 0.99 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.79 |
| rank IC x 100 | 0.56 | 0.65 |
| IC t-stat | 6.69 | 6.26 |
| P&L t-stat, gross, unsmoothed | 2.97 | 2.04 |
| Sharpe, gross, best-net half-life | 0.93 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **0.99** | 0.16 | -0.01 | 0.33 |
| unsmoothed (h0) | 1.00 | 0.99 | 0.16 | -0.01 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.03 | 0.08 | -0.04 | -0.01 | 0.60 | 0.03 | 0.34 | 0.15 | -0.38 | -0.32 | -0.17 | -0.21 | 0.31 | 0.49 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 1.00 | -0.25% | 1.28% | 10.1% |
| 2 | -0.01 | 0.86 | -0.01% | 0.83% | 6.6% |
| 5 | 0.16 | 0.83 | 0.20% | 0.60% | 4.8% |
| 10 | 0.28 | 0.82 | 0.36% | 0.47% | 3.8% |
| 20 | 0.40 | 0.85 | 0.54% | 0.40% | 3.2% |
| 40 | 0.51 | 0.91 | 0.74% | 0.36% | 2.8% |
| 60 | 0.57 | 0.93 | 0.85% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.50 | 0.51 | 0.50 | 0.50 | 0.51 | 0.53 | 0.50 | 0.51 | 0.49 | 0.48 | 0.47 | 0.46 | 0.44 | 0.44 | 0.42 | 0.42 | 0.41 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.33 | 1.45 | 0.48 | 1.45 | 0.48 | -0.11 | -0.56 |
| 2014 | 0.41 | 1.90 | -0.13 | 1.90 | -0.13 | 1.88 | 1.28 |
| 2015 | 1.00 | 2.64 | 1.44 | 2.64 | 1.44 | 2.44 | 2.08 |
| 2016 | 0.34 | -0.76 | -2.28 | -0.76 | -2.28 | -1.66 | -2.04 |
| 2017 | 0.71 | 1.48 | -0.23 | 1.48 | -0.23 | 2.23 | 1.77 |
| 2018 | 0.55 | 0.94 | -0.43 | 0.94 | -0.43 | 1.64 | 1.18 |
| 2019 | 0.03 | -0.83 | -2.17 | -0.83 | -2.17 | -0.68 | -1.10 |
| 2020 | 0.47 | 0.58 | -0.43 | 0.58 | -0.43 | 0.54 | 0.24 |
| 2021 | 1.08 | 2.19 | 1.16 | 2.19 | 1.16 | 3.13 | 2.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: -28% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.32% against 1.25%).
- Against the market: long side 1.00% a year (Sharpe 0.66), short side 0.23% (Sharpe 0.16; positive = its names lagged the market); long share 81%. Raw: long 7.29%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.07% | 0.12 | 0.25 |
| mid | 47% | 0.59% | 0.86 | 0.28 |
| high | 47% | 0.59% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.052% | -4.2% | 1756 |
| SJM@2004-01-02 | SJM | 0.050% | 4.0% | 1760 |
| GME@2004-01-02 | GME | -0.046% | -3.7% | 1470 |
| PKE@2004-01-02 | PKE | -0.045% | -3.6% | 52 |
| ATU@2004-01-02 | EPAC | -0.042% | -3.4% | 1537 |
| SONC@2004-01-02 |  | -0.041% | -3.3% | 1069 |
| ESL@2004-01-02 |  | -0.039% | -3.1% | 1103 |
| ADSK@2004-01-02 | ADSK | 0.037% | 3.0% | 1746 |
| THO@2004-01-02 | THO | 0.037% | 3.0% | 1716 |
| NAV@2004-01-02 |  | 0.033% | 2.6% | 1668 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.07133 | -8.6% | -0.6110% | -4.9% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.08135 | 5.6% | 0.4553% | 3.7% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.13534 | 3.1% | 0.4141% | 3.3% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03598 | -11.2% | 0.4028% | 3.2% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.06022 | 5.7% | 0.3429% | 2.8% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.07338 | -3.5% | -0.2540% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00173 | 134.8% | -0.2333% | -1.9% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.08690 | 2.6% | 0.2267% | 1.8% |  |
| 2013-06-10 | TTWO@2004-01-02 | TTWO | 0.08485 | -2.6% | -0.2199% | -1.8% |  |
| 2013-06-10 | COO@2004-01-02 | COO | 0.15170 | 1.4% | 0.2061% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.58 | 0.89 |

## Trials

Trials in this window, every evaluation counted: **60,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
