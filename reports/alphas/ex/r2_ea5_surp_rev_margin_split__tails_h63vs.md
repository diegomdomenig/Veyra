# r2_ea5_surp_rev_margin_split__tails_h63vs

EA5 DIAGNOSTIC: minus the absolute catalogue score |z(rev) + 0.25 z(margin)|, held 63 sessions, inverse-volatility sizing (the event study's extreme quintiles lag the middle ones).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | -0.12 |
| residual Sharpe after momentum and reversal | 0.45 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.20 |
| rank IC x 100 | 0.12 | 0.22 |
| IC t-stat | 1.66 | 2.17 |
| P&L t-stat, gross, unsmoothed | 0.31 | -0.37 |
| Sharpe, gross, best-net half-life | 0.51 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.45** | 0.18 | -0.04 | 0.26 |
| unsmoothed (h0) | 0.10 | -0.05 | 0.13 | -0.01 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | 0.12 | 0.07 | -0.06 | -0.11 | 0.45 | 0.10 | 0.40 | 0.05 | -0.38 | -0.40 | -0.31 | -0.34 | 0.20 | 0.43 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.10 | -0.91% | 0.80% | 6.4% |
| 2 | -0.47 | 0.16 | -0.61% | 0.58% | 4.6% |
| 5 | -0.34 | 0.23 | -0.45% | 0.51% | 4.0% |
| 10 | -0.20 | 0.31 | -0.28% | 0.46% | 3.7% |
| 20 | -0.06 | 0.40 | -0.08% | 0.42% | 3.3% |
| 40 | 0.07 | 0.47 | 0.11% | 0.38% | 3.0% |
| 60 | 0.14 | 0.51 | 0.22% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.14 | 0.14 | 0.16 | 0.16 | 0.16 | 0.15 | 0.16 | 0.14 | 0.15 | 0.15 | 0.15 | 0.17 | 0.17 | 0.16 | 0.17 | 0.17 | 0.18 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -0.81 | -1.10 | -0.54 | -1.04 | -0.81 | -1.10 |
| 2013 | -0.36 | -1.35 | -1.96 | -1.67 | -2.83 | -1.35 | -1.96 |
| 2014 | 0.07 | 1.45 | 0.89 | -0.27 | -1.51 | 1.45 | 0.89 |
| 2015 | 0.25 | 1.25 | 0.82 | 0.56 | -0.29 | 1.25 | 0.82 |
| 2016 | -0.27 | -1.52 | -1.99 | -1.92 | -2.87 | -1.52 | -1.99 |
| 2017 | 0.25 | 1.48 | 0.88 | 0.38 | -0.79 | 1.48 | 0.88 |
| 2018 | 0.66 | 3.12 | 2.69 | 2.22 | 1.31 | 3.12 | 2.69 |
| 2019 | 0.33 | 0.17 | -0.16 | 0.11 | -0.61 | 0.17 | -0.16 |
| 2020 | 0.76 | 2.31 | 2.06 | 2.25 | 1.69 | 2.31 | 2.06 |
| 2021 | -0.30 | -1.85 | -2.22 | -2.23 | -3.27 | -1.85 | -2.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 5% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.82% against 0.81%).
- Against the market: long side 0.64% a year (Sharpe 0.33), short side 0.18% (Sharpe 0.10; positive = its names lagged the market); long share 79%. Raw: long 8.28%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.26% | 0.36 | 0.28 |
| mid | 4% | 0.03% | 0.05 | 0.31 |
| high | 64% | 0.52% | 0.59 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRNT@2004-01-02 | VRNT | -0.067% | -8.2% | 2407 |
| BF.B@2004-01-02 | BF.B | -0.064% | -7.8% | 2407 |
| CYBX@2004-01-02 | LIVN | 0.058% | 7.2% | 2407 |
| CMN@2004-01-02 |  | 0.054% | 6.7% | 2280 |
| ABM@2004-01-02 | ABM | 0.053% | 6.5% | 2407 |
| KWR@2004-01-02 | KWR | 0.045% | 5.5% | 2371 |
| WCN@2004-01-02 | WCN | 0.044% | 5.5% | 2376 |
| UNH@2004-01-02 | UNH | 0.044% | 5.4% | 2379 |
| ALOG@2004-01-02 |  | -0.041% | -5.1% | 1525 |
| TTWO@2004-01-02 | TTWO | -0.040% | -5.0% | 2242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.16961 | -3.5% | -0.5934% | -7.3% |  |
| 2012-06-14 | CMN@2004-01-02 | CMN | 0.12115 | 3.9% | 0.4669% | 5.8% |  |
| 2012-06-21 | CMN@2004-01-02 | CMN | 0.09776 | -4.6% | -0.4455% | -5.5% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.07928 | 5.6% | 0.4419% | 5.4% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.10343 | -4.2% | 0.4349% | 5.4% |  |
| 2012-06-19 | VRNT@2004-01-02 | VRNT | 0.12331 | 3.5% | 0.4287% | 5.3% |  |
| 2012-06-25 | ABM@2004-01-02 | ABM | -0.08239 | -4.9% | 0.4025% | 5.0% |  |
| 2012-06-11 | ALOG@2004-01-02 | ALOG | -0.17388 | -2.0% | 0.3562% | 4.4% |  |
| 2012-06-15 | ALOG@2004-01-02 | ALOG | -0.12530 | 2.7% | -0.3389% | -4.2% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.03357 | -9.4% | -0.3147% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -131% of the gross P&L (11% of the absolute contributions); top 10 names: 163%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.13% against 0.13%).
- Against the market: long side 0.31% a year (Sharpe 0.16), short side -0.19% (Sharpe -0.10; positive = its names lagged the market); long share 253%. Raw: long 7.96%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.08% | 0.12 | 0.28 |
| mid | -67% | -0.09% | -0.13 | 0.31 |
| high | 103% | 0.13% | 0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.071% | 54.6% | 2041 |
| VRNT@2004-01-02 | VRNT | -0.064% | -49.3% | 2107 |
| BF.B@2004-01-02 | BF.B | -0.052% | -40.1% | 1052 |
| PKE@2004-01-02 | PKE | 0.051% | 39.0% | 282 |
| ABM@2004-01-02 | ABM | 0.041% | 31.5% | 1987 |
| CASY@2004-01-02 | CASY | 0.034% | 26.4% | 2257 |
| WLP@2004-01-02 | ANTM | 0.034% | 25.8% | 2086 |
| LULU@2007-07-30 | LULU | 0.033% | 25.6% | 2279 |
| SONC@2004-01-02 |  | 0.033% | 25.2% | 1448 |
| MKTX@2004-11-05 | MKTX | 0.032% | 24.5% | 2218 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.17563 | -3.5% | -0.6145% | -47.3% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.09351 | 5.6% | 0.5212% | 40.1% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | 0.05492 | -6.9% | -0.3785% | -29.1% |  |
| 2012-06-19 | VRNT@2004-01-02 | VRNT | 0.10734 | 3.5% | 0.3732% | 28.7% |  |
| 2012-06-11 | ALOG@2004-01-02 | ALOG | -0.16579 | -2.0% | 0.3396% | 26.1% |  |
| 2012-06-25 | ABM@2004-01-02 | ABM | -0.06860 | -4.9% | 0.3351% | 25.8% |  |
| 2012-06-14 | CMN@2004-01-02 | CMN | 0.08175 | 3.9% | 0.3150% | 24.2% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.03318 | -9.4% | -0.3111% | -23.9% |  |
| 2012-06-21 | CMN@2004-01-02 | CMN | 0.06766 | -4.6% | -0.3083% | -23.7% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | 0.05310 | 5.7% | 0.3024% | 23.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.07 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **40,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
