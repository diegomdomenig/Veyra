# r2_fl49_shelf_runup_hazard__ctrl_placebo

FL49 placebo control: minus max(U, 0) for firms with no open shelf of either kind (no unused non-automatic shelf from the last 252 sessions, no unused automatic shelf from the last 1,095 days); U as in the main (63 sessions to t-1); others 0.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 11% / -18% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.74 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.05% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.33 |
| residual Sharpe after momentum and reversal | 0.12 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.32 |
| rank IC x 100 | -0.25 | -0.16 |
| IC t-stat | -1.74 | -0.93 |
| P&L t-stat, gross, unsmoothed | 0.76 | 1.10 |
| Sharpe, gross, best-net half-life | 0.15 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.59 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.12** | -0.32 | 0.35 | 0.55 |
| unsmoothed (h0) | 0.26 | 0.12 | -0.32 | 0.35 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.34 | -0.01 | -0.11 | 0.06 | 0.21 | -0.54 | -0.35 | -0.16 | -0.35 | 0.25 | 0.31 | 0.23 | 0.23 | -0.11 | 0.59 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.26 | -1.31% | 1.74% | 13.8% |
| 2 | -0.27 | 0.15 | -0.73% | 0.87% | 6.9% |
| 5 | -0.27 | 0.05 | -0.74% | 0.64% | 5.0% |
| 10 | -0.30 | -0.02 | -0.83% | 0.52% | 4.2% |
| 20 | -0.36 | -0.11 | -1.03% | 0.45% | 3.5% |
| 40 | -0.44 | -0.22 | -1.31% | 0.39% | 3.1% |
| 60 | -0.49 | -0.29 | -1.48% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.23 | -0.23 | -0.27 | -0.29 | -0.30 | -0.30 | -0.30 | -0.32 | -0.31 | -0.34 | -0.39 | -0.37 | -0.39 | -0.36 | -0.38 | -0.39 | -0.42 | -0.44 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.95 | 0.86 | 1.95 | 0.86 | 1.79 | 1.21 |
| 2013 | -0.23 | -0.12 | -1.52 | -0.12 | -1.52 | -0.17 | -0.91 |
| 2014 | -0.56 | -0.89 | -1.94 | -0.89 | -1.94 | -0.69 | -1.26 |
| 2015 | -1.00 | -1.16 | -1.96 | -1.16 | -1.96 | -1.11 | -1.54 |
| 2016 | -0.07 | 0.66 | -0.31 | 0.66 | -0.31 | 1.03 | 0.50 |
| 2017 | -0.10 | -0.31 | -1.36 | -0.31 | -1.36 | -0.33 | -0.89 |
| 2018 | -0.50 | -0.69 | -1.66 | -0.69 | -1.66 | -0.99 | -1.51 |
| 2019 | 0.44 | 1.54 | 0.60 | 1.54 | 0.60 | 1.56 | 1.06 |
| 2020 | -0.06 | 0.89 | 0.48 | 0.89 | 0.48 | 0.36 | 0.13 |
| 2021 | -0.61 | -0.04 | -0.81 | -0.04 | -0.81 | -0.10 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.64% against 0.68%).
- Against the market: long side 0.40% a year (Sharpe 0.42), short side 0.28% (Sharpe 0.14; positive = its names lagged the market); long share 59%. Raw: long 8.27%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.03% | -0.03 | 0.33 |
| mid | 68% | 0.46% | 0.43 | 0.33 |
| high | 36% | 0.25% | 0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.072% | -10.7% | 2285 |
| AMC@2013-12-18 | AMC | -0.045% | -6.6% | 1449 |
| SGMS@2004-01-02 | SGMS | -0.035% | -5.1% | 2517 |
| APA@2004-01-02 | APA | 0.034% | 5.0% | 2496 |
| TSLA@2010-06-29 | TSLA | -0.033% | -4.8% | 2517 |
| DXPE@2004-01-02 | DXPE | 0.032% | 4.7% | 2161 |
| NVDA@2004-01-02 | NVDA | -0.030% | -4.4% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.029% | 4.3% | 1553 |
| BLUE@2013-06-19 | BLUE | -0.029% | -4.3% | 1826 |
| ASPS@2009-08-10 | ASPS | 0.029% | 4.2% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00203 | 95.2% | -0.1933% | -2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1884% | 2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1558% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00074 | 170.8% | 0.1257% | 1.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00114 | 108.3% | -0.1235% | -1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00095 | 120.1% | -0.1141% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00118 | 92.7% | -0.1095% | -1.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00112 | 96.0% | -0.1078% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00095 | 112.4% | -0.1063% | -1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00083 | 114.4% | 0.0948% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.26 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **49,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
