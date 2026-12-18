# r2_ea2_surp_in_surprise__ez_own_vs

EA2 control: the firm's usual surprise on releases with their own history, linear decay over 42 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.09** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.03 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.16 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.61 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.13 | -0.17 |
| residual Sharpe after momentum and reversal | 1.03 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.68 |
| rank IC x 100 | 0.17 | 0.25 |
| IC t-stat | 2.67 | 2.95 |
| P&L t-stat, gross, unsmoothed | -0.41 | -0.51 |
| Sharpe, gross, best-net half-life | 1.09 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.09 | **1.03** | 0.07 | -0.00 | 0.08 |
| unsmoothed (h0) | -0.13 | -0.24 | 0.08 | -0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | -0.05 | 0.10 | -0.02 | -0.00 | 0.26 | 0.02 | 0.32 | 0.03 | -0.22 | -0.23 | -0.02 | -0.18 | 0.16 | 0.19 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | -0.13 | -2.30% | 1.91% | 15.2% |
| 2 | -1.00 | 0.20 | -1.17% | 1.19% | 9.4% |
| 5 | -0.41 | 0.51 | -0.45% | 0.80% | 6.3% |
| 10 | 0.09 | 0.78 | 0.09% | 0.53% | 4.2% |
| 20 | 0.38 | 0.94 | 0.41% | 0.39% | 3.1% |
| 40 | 0.54 | 1.04 | 0.59% | 0.32% | 2.6% |
| 60 | 0.61 | 1.09 | 0.67% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.22 | 0.23 | 0.23 | 0.24 | 0.23 | 0.23 | 0.23 | 0.27 | 0.28 | 0.29 | 0.28 | 0.27 | 0.29 | 0.29 | 0.29 | 0.31 | 0.31 | 0.34 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.01 | 0.11 | -0.34 | -0.20 | -1.26 | 0.11 | -0.34 |
| 2014 | 0.13 | 1.68 | 1.06 | 0.66 | -1.58 | 1.68 | 1.06 |
| 2015 | 0.44 | 3.11 | 2.58 | 2.10 | 0.33 | 3.11 | 2.58 |
| 2016 | -0.36 | -0.26 | -0.74 | -2.67 | -4.33 | -0.26 | -0.74 |
| 2017 | 0.25 | 2.13 | 1.56 | -0.04 | -2.17 | 2.13 | 1.56 |
| 2018 | 0.37 | 2.23 | 1.72 | 0.03 | -2.11 | 2.23 | 1.72 |
| 2019 | 0.12 | 0.15 | -0.39 | -0.30 | -2.30 | 0.15 | -0.39 |
| 2020 | 0.08 | -0.15 | -0.65 | -0.85 | -2.20 | -0.15 | -0.65 |
| 2021 | 0.39 | 2.26 | 1.81 | 0.68 | -1.11 | 2.26 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.09

- Top 1% of name-days: -15% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 1.25% against 1.19%).
- Against the market: long side 0.82% a year (Sharpe 0.60), short side 0.38% (Sharpe 0.31; positive = its names lagged the market); long share 68%. Raw: long 7.10%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.50% | 0.71 | 0.27 |
| mid | 29% | 0.34% | 0.44 | 0.29 |
| high | 29% | 0.35% | 0.55 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SJM@2004-01-02 | SJM | 0.080% | 6.8% | 2159 |
| COO@2004-01-02 | COO | -0.045% | -3.8% | 2158 |
| STMP@2004-01-02 |  | 0.043% | 3.7% | 2078 |
| ADM@2004-01-02 | ADM | -0.043% | -3.6% | 2159 |
| PEGA@2004-01-02 | PEGA | -0.041% | -3.5% | 2159 |
| THO@2004-01-02 | THO | -0.038% | -3.2% | 2156 |
| UNF@2004-01-02 | UNF | 0.038% | 3.2% | 2145 |
| SPLK@2012-04-19 | SPLK | -0.037% | -3.1% | 2159 |
| TSLA@2010-06-29 | TSLA | -0.037% | -3.1% | 2115 |
| MOV@2004-01-02 | MOV | 0.032% | 2.7% | 2159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.18315 | 3.1% | 0.5603% | 4.7% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.05890 | -8.6% | 0.5046% | 4.3% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.08149 | 6.1% | 0.4973% | 4.2% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.09348 | -5.1% | -0.4804% | -4.1% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.07020 | 5.6% | -0.3929% | -3.3% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.12255 | -2.8% | 0.3491% | 2.9% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.02723 | -11.2% | -0.3049% | -2.6% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.10650 | -2.4% | -0.2563% | -2.2% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | 0.13358 | -1.8% | -0.2362% | -2.0% |  |
| 2013-06-13 | MOV@2004-01-02 | MOV | 0.09295 | 2.4% | 0.2237% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 301% of the gross P&L (14% of the absolute contributions); top 10 names: 146%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.17%).
- Against the market: long side 0.44% a year (Sharpe 0.25), short side -0.62% (Sharpe -0.41; positive = its names lagged the market); long share -243%. Raw: long 6.74%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | -0.03% | -0.04 | 0.26 |
| mid | 97% | -0.16% | -0.18 | 0.28 |
| high | -16% | 0.03% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.108% | 64.6% | 1255 |
| HRB@2004-01-02 | HRB | -0.059% | 35.7% | 1383 |
| CMTL@2004-01-02 | CMTL | 0.057% | -34.1% | 1274 |
| THO@2004-01-02 | THO | -0.056% | 33.7% | 1442 |
| SPLK@2012-04-19 | SPLK | -0.043% | 25.7% | 1402 |
| UNF@2004-01-02 | UNF | 0.043% | -25.5% | 1337 |
| CMN@2004-01-02 |  | -0.039% | 23.5% | 1325 |
| KMX@2004-01-02 | KMX | 0.039% | -23.3% | 1416 |
| HRL@2004-01-02 | HRL | -0.038% | 23.0% | 1401 |
| TIF@2004-01-02 |  | -0.038% | 22.6% | 1217 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.18315 | 3.1% | 0.5603% | -33.7% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.09525 | -5.1% | -0.4894% | 29.4% |  |
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.08527 | -5.2% | -0.4461% | 26.8% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.14337 | -2.8% | 0.4084% | -24.5% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.07020 | 5.6% | -0.3929% | 23.6% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.04226 | -8.6% | 0.3620% | -21.7% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00701 | 48.1% | 0.3377% | -20.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00229 | 134.8% | -0.3083% | 18.5% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.02563 | -11.2% | -0.2870% | 17.2% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.04507 | 6.1% | 0.2751% | -16.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.12 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **22,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
