# r2_fl34_nt_late_filing_drift__ntk

FL34 late-filing drift: minus the sum over the firm's NT 10-K notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; NT 10-K only; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.25 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.29 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -287% / 45% / -99% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0039 / -0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 1.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.32 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.22 | 0.16 |
| residual Sharpe after momentum and reversal | 0.25 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.26 |
| rank IC x 100 | -0.42 | 0.07 |
| IC t-stat | -2.21 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.50 |
| Sharpe, gross, best-net half-life | 0.38 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.18 |
| best-net half-life | 10 | 10 |
| style R² | 0.05 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.38 | **0.25** | 0.16 | 0.08 | 0.04 |
| unsmoothed (h0) | 0.22 | 0.11 | 0.15 | 0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.03 | 0.00 | 0.02 | -0.04 | 0.16 | -0.08 | 0.06 | 0.06 | -0.08 | -0.06 | -0.06 | -0.06 | 0.08 | 0.05 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.22 | 0.01% | 0.61% | 4.8% |
| 2 | 0.03 | 0.22 | 0.10% | 0.49% | 3.9% |
| 5 | 0.13 | 0.31 | 0.49% | 0.44% | 3.5% |
| 10 | 0.20 | 0.38 | 0.73% | 0.40% | 3.2% |
| 20 | 0.18 | 0.36 | 0.64% | 0.36% | 2.9% |
| 40 | 0.12 | 0.29 | 0.39% | 0.34% | 2.7% |
| 60 | 0.08 | 0.26 | 0.26% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.45 | -0.43 | -0.40 | -0.39 | -0.38 | -0.38 | -0.37 | -0.36 | -0.39 | -0.40 | -0.37 | -0.35 | -0.32 | -0.29 | -0.29 | -0.29 | -0.32 | -0.34 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.11 | -0.76 | -0.94 | -0.80 | -1.01 | -0.76 | -0.94 |
| 2013 | -0.18 | 1.63 | 1.44 | 1.08 | 0.87 | 1.63 | 1.44 |
| 2014 | -1.52 | -0.07 | -0.24 | -0.44 | -0.66 | -0.07 | -0.24 |
| 2015 | -0.93 | -0.49 | -0.69 | -1.09 | -1.37 | -0.49 | -0.69 |
| 2016 | 0.39 | 0.29 | 0.09 | -0.42 | -0.66 | 0.29 | 0.09 |
| 2017 | -0.73 | 1.43 | 1.21 | 1.29 | 1.06 | 1.43 | 1.21 |
| 2018 | 0.49 | 1.91 | 1.73 | 1.56 | 1.37 | 1.91 | 1.73 |
| 2019 | 0.40 | -0.20 | -0.41 | 0.00 | -0.26 | -0.20 | -0.41 |
| 2020 | 0.22 | 0.69 | 0.54 | 1.04 | 0.86 | 0.69 | 0.54 |
| 2021 | -1.20 | -0.53 | -0.69 | -0.66 | -0.86 | -0.53 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.38

- Top 1% of name-days: -287% of the gross P&L (45% of the absolute contributions); top 10 names: -99%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.03% against 1.38%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 1.39% (Sharpe 0.35; positive = its names lagged the market); long share -0%. Raw: long 7.86%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.59% | 0.23 | 0.45 |
| mid | -11% | -0.15% | -0.07 | 0.31 |
| high | 69% | 0.95% | 0.50 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.518% | -37.5% | 547 |
| CWEI@2004-01-02 |  | -0.364% | -26.4% | 1340 |
| CRS@2004-01-02 | CRS | -0.323% | -23.4% | 2517 |
| DXC@2017-04-03 | DXC | 0.276% | 20.0% | 946 |
| SOLR@2008-07-24 |  | 0.271% | 19.7% | 506 |
| TSLA@2010-06-29 | TSLA | -0.264% | -19.2% | 2517 |
| CSC@2004-01-02 |  | -0.234% | -16.9% | 1340 |
| FLR@2004-01-02 | FLR | -0.229% | -16.6% | 2517 |
| ESI@2004-01-02 | ESI | 0.219% | 15.9% | 691 |
| CAKE@2004-01-02 | CAKE | -0.206% | -15.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-02-22 | ARUN@2007-03-27 | ARUN | -0.07259 | 22.1% | -1.6063% | -11.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01360 | -92.8% | 1.2614% | 9.2% | yes |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.06500 | 18.5% | -1.2052% | -8.7% |  |
| 2012-02-06 | RAH@2004-01-02 | RAH | -0.06660 | -15.3% | 1.0221% | 7.4% |  |
| 2012-03-09 | REE@2010-08-18 | REE | -0.04423 | 20.4% | -0.9002% | -6.5% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.02161 | 40.2% | -0.8693% | -6.3% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.01770 | -48.0% | 0.8495% | 6.2% |  |
| 2015-03-04 | BOBE@2004-01-02 | BOBE | -0.03653 | -22.3% | 0.8134% | 5.9% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.02325 | 33.9% | -0.7891% | -5.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01411 | -55.0% | 0.7760% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -450% of the gross P&L (46% of the absolute contributions); top 10 names: -209%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.55% against 0.87%).
- Against the market: long side -0.19% a year (Sharpe -0.10), short side 1.05% (Sharpe 0.24; positive = its names lagged the market); long share -22%. Raw: long 7.68%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.39% | 0.14 | 0.45 |
| mid | 9% | 0.08% | 0.03 | 0.31 |
| high | 46% | 0.40% | 0.19 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.779% | -90.0% | 547 |
| CRS@2004-01-02 | CRS | -0.434% | -50.2% | 2517 |
| CSC@2004-01-02 |  | -0.366% | -42.3% | 1340 |
| DXC@2017-04-03 | DXC | 0.280% | 32.4% | 946 |
| CWEI@2004-01-02 |  | -0.279% | -32.2% | 1340 |
| WRLD@2004-01-02 | WRLD | -0.268% | -30.9% | 2517 |
| SOLR@2008-07-24 |  | 0.265% | 30.6% | 506 |
| ESI@2004-01-02 | ESI | 0.234% | 27.0% | 691 |
| TSLA@2010-06-29 | TSLA | -0.230% | -26.5% | 2517 |
| BKS@2004-01-02 | BKS | -0.229% | -26.5% | 1654 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-02-22 | ARUN@2007-03-27 | ARUN | -0.11418 | 22.1% | -2.5264% | -29.2% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.08592 | 18.5% | -1.5931% | -18.4% |  |
| 2012-02-06 | RAH@2004-01-02 | RAH | -0.10193 | -15.3% | 1.5643% | 18.1% |  |
| 2018-01-04 | INSY@2013-05-02 | INSY | -0.05070 | -26.3% | 1.3338% | 15.4% |  |
| 2018-01-26 | WRLD@2004-01-02 | WRLD | -0.06542 | 20.1% | -1.3147% | -15.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01389 | -92.8% | 1.2881% | 14.9% | yes |
| 2018-02-02 | OSIS@2004-01-02 | OSIS | -0.06795 | -18.0% | 1.2243% | 14.2% |  |
| 2019-02-01 | SYMC@2004-01-02 | SYMC | -0.11306 | 9.0% | -1.0166% | -11.8% |  |
| 2014-01-28 | WRLD@2004-01-02 | WRLD | -0.07019 | 14.2% | -0.9956% | -11.5% |  |
| 2019-01-07 | CUTR@2004-03-31 | CUTR | -0.04586 | -21.7% | 0.9934% | 11.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.29 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **39,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
