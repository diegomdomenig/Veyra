# r2_in10_buy_dip__ctr1_thr1_k

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, the fall measured over the 10 sessions before K instead of before the trade, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 47% / 21% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 7.0% |
| cost-model cost a year | 3.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 1.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.84 |
| residual Sharpe after momentum and reversal | 0.89 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.81 |
| rank IC x 100 | -0.12 | -0.16 |
| IC t-stat | -0.54 | -0.86 |
| P&L t-stat, gross, unsmoothed | 2.11 | 2.57 |
| Sharpe, gross, best-net half-life | 0.52 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.24 |
| best-net half-life | 10 | 2 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.89** | -0.01 | -0.12 | 0.04 |
| unsmoothed (h0) | 0.71 | 0.89 | -0.01 | -0.12 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.05 | -0.01 | -0.03 | -0.05 | 0.02 | 0.17 | 0.02 | -0.03 | -0.03 | -0.06 | -0.10 | -0.06 | 0.02 | 0.05 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.71 | -0.18% | 1.63% | 12.9% |
| 2 | 0.03 | 0.63 | 0.07% | 1.19% | 9.5% |
| 5 | -0.07 | 0.47 | -0.15% | 1.04% | 8.3% |
| 10 | 0.06 | 0.52 | 0.15% | 0.88% | 7.0% |
| 20 | -0.08 | 0.26 | -0.18% | 0.56% | 4.4% |
| 40 | 0.06 | 0.38 | 0.12% | 0.41% | 3.2% |
| 60 | 0.05 | 0.37 | 0.10% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.08 | -0.08 | -0.04 | 0.07 | 0.15 | 0.17 | 0.17 | 0.23 | 0.24 | 0.38 | 0.36 | 0.39 | 0.40 | 0.47 | 0.50 | 0.61 | 0.71 | 0.70 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | -0.77 | -1.81 | -0.77 | -1.81 | -0.64 | -1.17 |
| 2013 | -0.70 | -0.22 | -1.03 | -0.22 | -1.03 | 0.72 | 0.24 |
| 2014 | 0.15 | 1.12 | 0.17 | 1.12 | 0.17 | 1.67 | 1.10 |
| 2015 | 0.70 | 1.70 | 0.96 | 1.70 | 0.96 | 1.32 | 0.89 |
| 2016 | -0.94 | 1.09 | 0.21 | 1.09 | 0.21 | -1.24 | -1.72 |
| 2017 | -0.78 | 0.59 | -0.19 | 0.59 | -0.19 | 1.11 | 0.66 |
| 2018 | -0.80 | 0.47 | -0.48 | 0.47 | -0.48 | 0.11 | -0.48 |
| 2019 | 0.74 | 0.62 | -0.31 | 0.62 | -0.31 | 1.10 | 0.63 |
| 2020 | 0.21 | 1.34 | 0.81 | 1.34 | 0.81 | 0.50 | 0.16 |
| 2021 | 0.70 | 0.54 | -0.13 | 0.54 | -0.13 | 0.38 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 126% of the gross P&L (47% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.58% against 1.59%).
- Against the market: long side 0.62% a year (Sharpe 0.25), short side 0.99% (Sharpe 0.38; positive = its names lagged the market); long share 39%. Raw: long 5.33%, short -3.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.48% | 0.30 | 0.19 |
| mid | 43% | 0.69% | 0.37 | 0.18 |
| high | 27% | 0.43% | 0.30 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.156% | 9.8% | 1334 |
| CRC@2014-12-01 | CRC | 0.141% | 8.9% | 600 |
| AVII@2004-01-02 | SRPT | 0.122% | 7.7% | 1360 |
| AMC@2013-12-18 | AMC | 0.108% | 6.8% | 913 |
| DBD@2004-01-02 | DBD | -0.103% | -6.4% | 1160 |
| AXK@2004-01-02 | AXDX | 0.103% | 6.4% | 766 |
| MINI@2004-01-02 | MINI | -0.102% | -6.4% | 1297 |
| PTLA@2013-05-22 | PTLA | 0.101% | 6.4% | 935 |
| NVAX@2004-01-02 | NVAX | -0.100% | -6.3% | 566 |
| HEES@2006-01-31 | HEES | -0.097% | -6.1% | 1419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.02086 | 46.6% | 0.9714% | 6.1% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01431 | -41.0% | -0.5865% | -3.7% |  |
| 2015-10-06 | UNT@2004-01-02 | UNT | 0.01776 | 31.4% | 0.5572% | 3.5% |  |
| 2020-04-27 | CMN@2004-01-02 | CMD | -0.02422 | 21.2% | -0.5134% | -3.2% |  |
| 2017-09-25 | PLSE@2016-05-18 | PLSE | 0.02074 | 24.4% | 0.5068% | 3.2% |  |
| 2020-12-07 | CVM@2004-01-02 | CVM | -0.02669 | 18.5% | -0.4929% | -3.1% |  |
| 2021-06-02 | NVAX@2004-01-02 | NVAX | -0.02664 | 17.8% | -0.4746% | -3.0% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01258 | -36.7% | -0.4611% | -2.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00683 | -61.3% | 0.4183% | 2.6% |  |
| 2012-12-21 | HLF@2004-12-16 | HLF | 0.02172 | -19.1% | -0.4144% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.22 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **41,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
