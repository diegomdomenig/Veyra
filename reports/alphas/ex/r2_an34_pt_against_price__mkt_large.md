# r2_an34_pt_against_price__mkt_large

As mkt, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 110% / 12% / 27% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 50% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.85.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.23 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.31 | 0.19 |
| residual Sharpe after momentum and reversal | 0.20 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.16 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.78 | 1.33 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.63 |
| Sharpe, gross, best-net half-life | 0.27 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.11 |
| best-net half-life | 5 | 5 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.20** | 0.13 | 0.06 | 0.03 |
| unsmoothed (h0) | 0.31 | 0.20 | 0.13 | 0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | 0.08 | -0.06 | 0.03 | 0.01 | 0.15 | -0.03 | 0.07 | -0.02 | -0.06 | -0.05 | -0.04 | -0.07 | 0.10 | 0.04 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.31 | 0.25% | 1.18% | 9.4% |
| 2 | 0.10 | 0.28 | 0.45% | 0.75% | 6.0% |
| 5 | 0.11 | 0.27 | 0.49% | 0.60% | 4.7% |
| 10 | -0.13 | 0.02 | -0.55% | 0.48% | 3.8% |
| 20 | -0.40 | -0.27 | -1.67% | 0.40% | 3.2% |
| 40 | -0.48 | -0.35 | -1.97% | 0.36% | 2.8% |
| 60 | -0.47 | -0.35 | -2.07% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.07 | 0.04 | 0.02 | 0.03 | 0.03 | 0.00 | 0.01 | 0.07 | 0.05 | 0.05 | 0.03 | 0.04 | -0.03 | 0.00 | -0.03 | -0.03 | -0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.27 | 0.08 | 0.27 | 0.08 | 0.65 | 0.51 |
| 2013 | -0.24 | -0.98 | -1.34 | -0.98 | -1.34 | -1.18 | -1.37 |
| 2014 | 0.33 | 1.43 | 1.11 | 1.43 | 1.11 | 1.85 | 1.69 |
| 2015 | -0.49 | -0.60 | -0.80 | -0.60 | -0.80 | 0.92 | 0.78 |
| 2016 | 0.43 | -0.81 | -0.91 | -0.81 | -0.91 | -0.19 | -0.27 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.23 | -1.67 | -1.92 | -1.67 | -1.92 | -0.53 | -0.66 |
| 2019 | 0.07 | -0.41 | -0.76 | -0.41 | -0.76 | -1.03 | -1.23 |
| 2020 | 0.23 | 1.71 | 1.36 | 1.71 | 1.36 | 1.07 | 0.83 |
| 2021 | 0.06 | 1.79 | 1.48 | 1.79 | 1.48 | 1.97 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 110% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.11% against 1.55%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side 1.53% (Sharpe 0.38; positive = its names lagged the market); long share 1%. Raw: long 5.97%, short -4.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.07% | 0.10 | 0.01 |
| mid | 78% | 1.21% | 0.50 | 0.08 |
| high | 18% | 0.27% | 0.06 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXPE@2005-08-09 | EXPE | -0.442% | -28.5% | 126 |
| CLF@2004-01-02 | CLF | -0.365% | -23.5% | 172 |
| CLR@2007-05-15 | CLR | 0.353% | 22.7% | 165 |
| FANG@2012-10-12 | FANG | 0.317% | 20.4% | 379 |
| NFLX@2004-01-02 | NFLX | -0.310% | -20.0% | 505 |
| LULU@2007-07-30 | LULU | 0.306% | 19.7% | 379 |
| IPOA@2017-09-29 | SPCE | 0.291% | 18.7% | 42 |
| URBN@2004-01-02 | URBN | -0.272% | -17.5% | 148 |
| SFIX@2017-11-17 | SFIX | 0.271% | 17.5% | 95 |
| PANW@2012-07-20 | PANW | 0.265% | 17.1% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.05006 | 74.3% | 3.7200% | 24.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.04697 | 61.9% | 2.9079% | 18.8% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.08740 | 30.5% | 2.6686% | 17.2% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | -0.03086 | -51.3% | 1.5827% | 10.2% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.05223 | -29.3% | -1.5303% | -9.9% |  |
| 2014-11-28 | CLR@2007-05-15 | CLR | -0.06643 | -19.9% | 1.3229% | 8.5% |  |
| 2016-05-04 | TWTR@2013-11-07 | TWTR | -0.20757 | 5.9% | -1.2297% | -7.9% |  |
| 2021-07-12 | IPOA@2017-09-29 | SPCE | -0.06380 | -17.3% | 1.1036% | 7.1% |  |
| 2020-02-05 | BIIB@2004-01-02 | BIIB | 0.06289 | 17.5% | 1.1006% | 7.1% |  |
| 2014-12-12 | VCG@2005-02-09 | WIN | -0.10927 | -9.7% | 1.0601% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.05 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **92,283**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
