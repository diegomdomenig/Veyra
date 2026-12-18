# r2_in2_buy_vs_pay__ctr0p5_z_fmv_large

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, PAY also counting stock awards reported at a price near the market, decayed over 60 sessions, z-scored, traded in the more liquid half only.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 183% / 26% / 75% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.20 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.65% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.85 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.47 |
| residual Sharpe after momentum and reversal | 0.71 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.77 |
| rank IC x 100 | -0.14 | -0.12 |
| IC t-stat | -1.20 | -1.00 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.56 |
| Sharpe, gross, best-net half-life | 0.71 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.71** | -0.04 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.44 | 0.43 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.04 | -0.06 | 0.04 | 0.00 | -0.10 | -0.07 | -0.05 | 0.02 | 0.09 | 0.01 | -0.02 | 0.01 | -0.04 | 0.03 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.44 | -0.30% | 1.15% | 9.1% |
| 2 | -0.12 | 0.33 | -0.28% | 0.81% | 6.5% |
| 5 | -0.06 | 0.33 | -0.14% | 0.68% | 5.4% |
| 10 | 0.04 | 0.39 | 0.09% | 0.57% | 4.6% |
| 20 | 0.19 | 0.51 | 0.43% | 0.47% | 3.7% |
| 40 | 0.35 | 0.65 | 0.74% | 0.38% | 3.0% |
| 60 | 0.42 | 0.71 | 0.85% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.16 | -0.17 | -0.19 | -0.16 | -0.12 | -0.12 | -0.14 | -0.18 | -0.16 | -0.16 | -0.19 | -0.20 | -0.21 | -0.20 | -0.21 | -0.24 | -0.26 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.34 | 0.09 | 0.24 | -0.22 | 0.34 | 0.09 |
| 2013 | 0.11 | 1.02 | 0.70 | 1.40 | 0.73 | 1.02 | 0.70 |
| 2014 | -0.39 | 0.13 | -0.20 | 0.76 | 0.16 | 0.13 | -0.20 |
| 2015 | -0.37 | 1.03 | 0.75 | -0.35 | -0.92 | 1.03 | 0.75 |
| 2016 | 0.31 | 2.09 | 1.83 | 1.21 | 0.70 | 2.09 | 1.83 |
| 2017 | -0.08 | 1.70 | 1.35 | 2.34 | 1.70 | 1.70 | 1.35 |
| 2018 | -0.52 | -0.57 | -0.91 | -0.15 | -0.83 | -0.57 | -0.91 |
| 2019 | -0.50 | 0.88 | 0.58 | -0.58 | -1.21 | 0.88 | 0.58 |
| 2020 | -0.06 | 0.23 | -0.03 | 0.54 | 0.06 | 0.23 | -0.03 |
| 2021 | -0.41 | 0.35 | 0.05 | -0.83 | -1.43 | 0.35 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: 183% of the gross P&L (26% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.20% against 1.44%).
- Against the market: long side 0.77% a year (Sharpe 0.33), short side 0.65% (Sharpe 0.31; positive = its names lagged the market); long share 54%. Raw: long 8.65%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.21 | 0.01 |
| mid | 54% | 0.77% | 0.49 | 0.34 |
| high | 44% | 0.64% | 0.37 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.305% | 21.1% | 335 |
| MNK@2013-07-01 | MNK | 0.232% | 16.1% | 1301 |
| TDG@2006-03-15 | TDG | 0.200% | 13.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.162% | 11.2% | 2327 |
| GME@2004-01-02 | GME | -0.158% | -10.9% | 2284 |
| GMCR@2004-01-02 |  | 0.125% | 8.7% | 1068 |
| LC@2014-12-11 | LC | -0.115% | -8.0% | 571 |
| IMMU@2004-01-02 |  | 0.111% | 7.7% | 775 |
| KMI@2011-02-11 | KMI | 0.110% | 7.6% | 2495 |
| ACAD@2004-05-27 | ACAD | 0.108% | 7.5% | 2197 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00667 | 199.7% | 1.3328% | 9.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01326 | -64.1% | 0.8501% | 5.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01381 | 48.3% | 0.6671% | 4.6% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.01039 | -50.5% | -0.5243% | -3.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00715 | 71.9% | 0.5141% | 3.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00517 | 98.0% | 0.5068% | 3.5% |  |
| 2020-03-24 | MTDR@2012-02-02 | MTDR | -0.01278 | 35.9% | -0.4584% | -3.2% |  |
| 2020-03-16 | MTDR@2012-02-02 | MTDR | -0.01307 | -33.7% | 0.4406% | 3.1% |  |
| 2020-03-13 | MTDR@2012-02-02 | MTDR | -0.01309 | 30.7% | -0.4016% | -2.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00401 | 99.8% | 0.3999% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 268% of the gross P&L (29% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.87% against 1.10%).
- Against the market: long side 0.16% a year (Sharpe 0.06), short side 0.93% (Sharpe 0.37; positive = its names lagged the market); long share 15%. Raw: long 8.03%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 90% | 0.99% | 0.52 | 0.31 |
| high | 10% | 0.11% | 0.05 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.192% | 17.5% | 2225 |
| SGEN@2004-01-02 | SGEN | 0.165% | 15.1% | 2517 |
| LC@2014-12-11 | LC | -0.145% | -13.2% | 523 |
| MNK@2013-07-01 | MNK | 0.137% | 12.5% | 1284 |
| PAH@2014-01-23 | ESI | -0.136% | -12.4% | 553 |
| CD@2004-01-02 | CAR | -0.126% | -11.5% | 2220 |
| MDCO@2004-01-02 |  | 0.114% | 10.4% | 1320 |
| MCP@2010-07-29 | MCP | -0.110% | -10.0% | 522 |
| SM@2004-01-02 | SM | -0.106% | -9.7% | 2281 |
| TDG@2006-03-15 | TDG | 0.106% | 9.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01124 | 199.7% | 2.2447% | 20.5% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.01581 | 47.3% | 0.7473% | 6.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00926 | -64.1% | 0.5936% | 5.4% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.01379 | -39.2% | 0.5403% | 4.9% |  |
| 2014-02-06 | GMCR@2004-01-02 | GMCR | 0.01787 | 26.2% | 0.4688% | 4.3% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00624 | 73.1% | 0.4561% | 4.2% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01034 | -44.1% | -0.4559% | -4.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00624 | 67.6% | 0.4221% | 3.9% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | 0.00955 | -43.1% | -0.4115% | -3.8% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.01464 | 27.8% | 0.4073% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.15 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **24,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
