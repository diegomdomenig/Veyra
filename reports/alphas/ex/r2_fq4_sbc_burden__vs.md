# r2_fq4_sbc_burden__vs

The main score sized by inverse volatility.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.48** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.34 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.47 / -0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 11% / 3% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.49 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -2.21% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.51% / -1.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.48 | -0.32 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | -0.48 | -0.32 |
| residual Sharpe after momentum and reversal | -0.34 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.47 | -0.27 |
| rank IC x 100 | -0.22 | 0.09 |
| IC t-stat | -1.23 | 0.43 |
| P&L t-stat, gross, unsmoothed | -1.49 | -1.00 |
| Sharpe, gross, best-net half-life | -0.50 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.45 |
| best-net half-life | 2 | 40 |
| style R² | 0.74 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.48 | **-0.34** | -0.38 | 0.00 | 0.28 |
| unsmoothed (h0) | -0.48 | -0.34 | -0.38 | 0.00 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.08 | -0.46 | -0.02 | 0.03 | -0.21 | -0.48 | 0.01 | -0.45 | 0.08 | 0.46 | 0.45 | 0.55 | 0.51 | -0.43 | 0.74 | -1.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.48 | -2.22% | 0.40% | 3.2% |
| 2 | -0.69 | -0.50 | -2.21% | 0.36% | 2.9% |
| 5 | -0.69 | -0.50 | -2.21% | 0.35% | 2.7% |
| 10 | -0.70 | -0.51 | -2.22% | 0.34% | 2.7% |
| 20 | -0.71 | -0.53 | -2.24% | 0.33% | 2.6% |
| 40 | -0.72 | -0.53 | -2.22% | 0.33% | 2.6% |
| 60 | -0.74 | -0.55 | -2.25% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 | -0.22 | -0.22 | -0.22 | -0.23 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.21 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.73 | 0.28 | 0.73 | 0.28 | 0.68 | 0.27 |
| 2013 | 0.42 | 0.08 | -0.37 | 0.08 | -0.37 | 0.02 | -0.40 |
| 2014 | -0.17 | -0.90 | -1.24 | -0.90 | -1.24 | -0.90 | -1.22 |
| 2015 | -0.67 | -1.57 | -1.82 | -1.57 | -1.82 | -1.56 | -1.80 |
| 2016 | 0.63 | 1.47 | 1.25 | 1.47 | 1.25 | 1.43 | 1.22 |
| 2017 | -0.66 | -1.58 | -1.83 | -1.58 | -1.83 | -1.60 | -1.84 |
| 2018 | -0.84 | -1.69 | -1.94 | -1.69 | -1.94 | -1.69 | -1.92 |
| 2019 | -0.43 | -0.50 | -0.73 | -0.50 | -0.73 | -0.52 | -0.74 |
| 2020 | -1.46 | -1.64 | -1.75 | -1.64 | -1.75 | -1.65 | -1.76 |
| 2021 | 0.74 | 1.10 | 0.94 | 1.10 | 0.94 | 1.11 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.48

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -1.49% against -1.56%).
- Against the market: long side -0.50% a year (Sharpe -0.30), short side -1.10% (Sharpe -0.50; positive = its names lagged the market); long share 31%. Raw: long 7.38%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | 0.20% | 0.16 | 0.31 |
| mid | 37% | -0.58% | -0.46 | 0.33 |
| high | 75% | -1.18% | -0.87 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.074% | 4.8% | 2478 |
| AMZN@2004-01-02 | AMZN | -0.071% | 4.5% | 2517 |
| CPRT@2004-01-02 | CPRT | -0.065% | 4.2% | 2319 |
| UBNT@2011-10-14 | UI | 0.057% | -3.6% | 2307 |
| COST@2004-01-02 | COST | -0.056% | 3.6% | 2517 |
| AOS@2004-01-02 | AOS | 0.055% | -3.5% | 2512 |
| RHI@2004-01-02 | RHI | 0.053% | -3.4% | 2517 |
| TDY@2004-01-02 | TDY | 0.053% | -3.4% | 2476 |
| BAH@2010-11-17 | BAH | 0.051% | -3.3% | 2405 |
| IACI@2004-01-02 |  | -0.047% | 3.0% | 2150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1470% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00143 | 98.0% | -0.1403% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00089 | 151.2% | 0.1349% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00116 | 112.4% | 0.1301% | -0.8% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00199 | 58.6% | 0.1164% | -0.7% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00143 | 80.4% | -0.1152% | 0.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00105 | 101.1% | -0.1060% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00079 | 134.8% | 0.1060% | -0.7% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | 0.00293 | -33.7% | -0.0986% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00065 | 146.0% | 0.0949% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.11 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **55,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
