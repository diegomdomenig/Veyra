# r2_an52_pt_batch_relative__ctrl_mom

Control: the stock's own 42-session log return through t-1 on the main's live names.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 30% / 87% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 2.06% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 1.80% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.43 | -0.19 |
| residual Sharpe after momentum and reversal | 0.40 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.38 |
| rank IC x 100 | 0.03 | 0.07 |
| IC t-stat | 0.38 | 0.81 |
| P&L t-stat, gross, unsmoothed | -1.11 | -0.53 |
| Sharpe, gross, best-net half-life | 0.49 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.40** | 0.61 | -0.08 | 0.27 |
| unsmoothed (h0) | -0.43 | -0.28 | 0.31 | -0.53 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.06 | 0.03 | -0.03 | -0.04 | 0.48 | 0.03 | 0.18 | 0.16 | -0.21 | -0.19 | -0.24 | -0.13 | 0.18 | 0.28 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.43 | -4.55% | 2.00% | 15.9% |
| 2 | -0.57 | -0.36 | -3.24% | 1.06% | 8.4% |
| 5 | -0.35 | -0.18 | -1.95% | 0.78% | 6.2% |
| 10 | -0.05 | 0.09 | -0.29% | 0.61% | 4.9% |
| 20 | 0.11 | 0.22 | 0.58% | 0.48% | 3.8% |
| 40 | 0.23 | 0.33 | 1.21% | 0.42% | 3.3% |
| 60 | 0.38 | 0.49 | 2.06% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.07 | 0.08 | 0.11 | 0.11 | 0.10 | 0.10 | 0.15 | 0.16 | 0.15 | 0.17 | 0.20 | 0.26 | 0.21 | 0.18 | 0.13 | 0.19 | 0.14 | 0.11 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.50 | 0.35 | 0.04 | -0.58 | 0.50 | 0.35 |
| 2013 | 0.11 | 0.97 | 0.76 | 1.02 | 0.49 | 0.97 | 0.76 |
| 2014 | 0.37 | 2.26 | 2.15 | 1.11 | 0.87 | 2.26 | 2.15 |
| 2015 | -0.48 | 0.67 | 0.57 | -1.94 | -1.97 | 0.67 | 0.57 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.19 | -0.44 | -0.58 | -1.09 | -1.58 | -0.44 | -0.58 |
| 2019 | -0.03 | -0.00 | -0.14 | -0.83 | -1.42 | -0.00 | -0.14 |
| 2020 | -0.01 | -0.63 | -0.73 | -1.29 | -1.69 | -0.63 | -0.73 |
| 2021 | -0.02 | 1.54 | 1.40 | -0.98 | -1.61 | 1.54 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 53% of the gross P&L (30% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 2.69% against 2.65%).
- Against the market: long side 0.82% a year (Sharpe 0.16), short side 1.80% (Sharpe 0.29; positive = its names lagged the market); long share 31%. Raw: long 7.53%, short -4.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.34% | 0.16 | 0.07 |
| mid | 25% | 0.65% | 0.24 | 0.20 |
| high | 62% | 1.65% | 0.40 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | 0.759% | 28.7% | 1121 |
| OAS@2010-06-17 | OAS | 0.618% | 23.4% | 727 |
| BCEI@2011-12-15 |  | 0.459% | 17.4% | 833 |
| SPWRA@2008-09-30 | SPWR | 0.407% | 15.4% | 746 |
| TSO@2004-01-02 |  | 0.305% | 11.5% | 920 |
| ZS@2018-03-16 | ZS | 0.297% | 11.2% | 716 |
| CWEI@2004-01-02 | CWEI | -0.295% | -11.2% | 192 |
| APA@2004-01-02 | APA | -0.267% | -10.1% | 1352 |
| KOG@2006-06-21 |  | 0.265% | 10.0% | 49 |
| TWTR@2013-11-07 | TWTR | -0.240% | -9.1% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.10065 | -27.2% | 2.7357% | 10.4% |  |
| 2014-11-28 | WLL@2004-01-02 | WLL | -0.09765 | -21.4% | 2.0894% | 7.9% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.04519 | 45.4% | -2.0508% | -7.8% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.10978 | -18.5% | -2.0333% | -7.7% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.11589 | 14.8% | 1.7107% | 6.5% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.03516 | -48.6% | 1.7084% | 6.5% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.11500 | 14.7% | 1.6908% | 6.4% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.06637 | -24.1% | 1.5970% | 6.0% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.12508 | 11.8% | 1.4765% | 5.6% |  |
| 2014-12-17 | WLL@2004-01-02 | WLL | -0.08149 | 16.0% | -1.3019% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 42% of the gross P&L (22% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -2.84% against -2.41%).
- Against the market: long side -1.27% a year (Sharpe -0.23), short side -1.17% (Sharpe -0.18; positive = its names lagged the market); long share 52%. Raw: long 4.31%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | 0.29% | 0.10 | 0.05 |
| mid | 118% | -2.85% | -0.90 | 0.15 |
| high | -6% | 0.16% | 0.04 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LEAP@2005-06-29 | LEAP | 0.671% | -27.9% | 92 |
| REXX@2007-07-25 | REXX | -0.543% | 22.6% | 60 |
| NOG@2008-03-26 | NOG | -0.502% | 20.9% | 51 |
| SPWRA@2008-09-30 | SPWR | 0.394% | -16.4% | 200 |
| RGNX@2015-09-17 | RGNX | -0.359% | 14.9% | 290 |
| WLL@2004-01-02 | WLL | 0.350% | -14.5% | 361 |
| OAS@2010-06-17 | OAS | 0.347% | -14.4% | 167 |
| PVA@2004-01-02 | PVA | 0.333% | -13.9% | 131 |
| BAS@2005-12-09 | BAS | -0.313% | 13.0% | 58 |
| APA@2004-01-02 | APA | -0.256% | 10.6% | 884 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.05165 | 112.4% | 5.8057% | -24.1% |  |
| 2015-02-02 | CRK@2004-01-02 | CRK | -0.09769 | 25.2% | -2.4665% | 10.3% |  |
| 2014-12-17 | WLL@2004-01-02 | WLL | -0.13848 | 16.0% | -2.2123% | 9.2% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.07932 | -27.2% | 2.1560% | -9.0% |  |
| 2014-11-28 | BCEI@2011-12-15 | BCEI | -0.08883 | -23.7% | 2.1042% | -8.8% |  |
| 2014-11-28 | WLL@2004-01-02 | WLL | -0.09823 | -21.4% | 2.1018% | -8.7% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.08425 | -24.1% | 2.0272% | -8.4% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.12854 | 14.8% | 1.8973% | -7.9% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.10224 | -18.5% | -1.8936% | 7.9% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.08797 | -19.4% | -1.7056% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.06 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **93,165**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
