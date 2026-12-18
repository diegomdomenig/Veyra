# r2_in2_buy_vs_pay__ctr0p5_z_large

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, decayed over 60 sessions, z-scored, traded in the more liquid half only.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 207% / 25% / 64% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.81 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.55 |
| residual Sharpe after momentum and reversal | 0.63 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.74 |
| rank IC x 100 | -0.12 | -0.14 |
| IC t-stat | -1.07 | -1.12 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.80 |
| Sharpe, gross, best-net half-life | 0.63 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.63** | -0.05 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.51 | 0.50 | -0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | -0.06 | -0.07 | 0.06 | -0.01 | -0.14 | -0.09 | -0.09 | 0.01 | 0.12 | 0.05 | 0.03 | 0.06 | -0.06 | 0.05 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.51 | -0.15% | 1.13% | 9.0% |
| 2 | -0.04 | 0.41 | -0.10% | 0.80% | 6.4% |
| 5 | 0.00 | 0.40 | 0.01% | 0.67% | 5.3% |
| 10 | 0.08 | 0.44 | 0.19% | 0.57% | 4.5% |
| 20 | 0.20 | 0.52 | 0.44% | 0.47% | 3.7% |
| 40 | 0.29 | 0.60 | 0.61% | 0.38% | 3.0% |
| 60 | 0.33 | 0.63 | 0.66% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.16 | -0.17 | -0.13 | -0.10 | -0.10 | -0.11 | -0.15 | -0.15 | -0.15 | -0.17 | -0.17 | -0.19 | -0.18 | -0.24 | -0.25 | -0.28 | -0.29 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | -0.25 | -0.50 | 0.14 | -0.32 | -0.25 | -0.50 |
| 2013 | 0.19 | 0.94 | 0.60 | 1.69 | 1.01 | 0.94 | 0.60 |
| 2014 | -0.34 | -0.22 | -0.56 | 0.53 | -0.09 | -0.22 | -0.56 |
| 2015 | -0.31 | 1.17 | 0.89 | 0.35 | -0.22 | 1.17 | 0.89 |
| 2016 | 0.37 | 2.43 | 2.16 | 1.37 | 0.84 | 2.43 | 2.16 |
| 2017 | 0.07 | 1.60 | 1.23 | 2.31 | 1.64 | 1.60 | 1.23 |
| 2018 | -0.52 | -0.71 | -1.06 | -0.11 | -0.81 | -0.71 | -1.06 |
| 2019 | -0.57 | 1.15 | 0.83 | -0.37 | -1.00 | 1.15 | 0.83 |
| 2020 | -0.09 | 0.09 | -0.17 | 0.44 | -0.04 | 0.09 | -0.17 |
| 2021 | -0.50 | 0.23 | -0.07 | -0.81 | -1.38 | 0.23 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 207% of the gross P&L (25% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.03% against 1.25%).
- Against the market: long side 0.67% a year (Sharpe 0.28), short side 0.56% (Sharpe 0.27; positive = its names lagged the market); long share 55%. Raw: long 8.55%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.31 | 0.01 |
| mid | 50% | 0.63% | 0.42 | 0.33 |
| high | 46% | 0.57% | 0.34 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.292% | 23.4% | 335 |
| MNK@2013-07-01 | MNK | 0.217% | 17.4% | 1301 |
| TDG@2006-03-15 | TDG | 0.191% | 15.3% | 2517 |
| AVII@2004-01-02 | SRPT | 0.156% | 12.5% | 2327 |
| GME@2004-01-02 | GME | -0.151% | -12.1% | 2284 |
| RRC@2004-01-02 | RRC | -0.126% | -10.1% | 2329 |
| GMCR@2004-01-02 |  | 0.118% | 9.5% | 1068 |
| KMI@2011-02-11 | KMI | 0.105% | 8.4% | 2495 |
| LC@2014-12-11 | LC | -0.103% | -8.3% | 571 |
| SGEN@2004-01-02 | SGEN | 0.102% | 8.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00655 | 199.7% | 1.3075% | 10.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01234 | -64.1% | 0.7912% | 6.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01324 | 48.3% | 0.6393% | 5.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00692 | 71.9% | 0.4976% | 4.0% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00978 | -50.5% | -0.4936% | -4.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00468 | 98.0% | 0.4591% | 3.7% |  |
| 2020-03-24 | MTDR@2012-02-02 | MTDR | -0.01198 | 35.9% | -0.4294% | -3.4% |  |
| 2020-03-16 | MTDR@2012-02-02 | MTDR | -0.01217 | -33.7% | 0.4103% | 3.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00381 | 99.8% | 0.3798% | 3.0% |  |
| 2020-03-13 | MTDR@2012-02-02 | MTDR | -0.01222 | 30.7% | -0.3750% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 244% of the gross P&L (29% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.02% against 1.23%).
- Against the market: long side 0.27% a year (Sharpe 0.10), short side 0.96% (Sharpe 0.38; positive = its names lagged the market); long share 22%. Raw: long 8.15%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 92% | 1.14% | 0.62 | 0.31 |
| high | 8% | 0.09% | 0.05 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.175% | 14.2% | 2225 |
| SGEN@2004-01-02 | SGEN | 0.157% | 12.8% | 2517 |
| SM@2004-01-02 | SM | -0.137% | -11.1% | 2281 |
| RRC@2004-01-02 | RRC | -0.137% | -11.1% | 2329 |
| MNK@2013-07-01 | MNK | 0.136% | 11.1% | 1284 |
| LC@2014-12-11 | LC | -0.135% | -10.9% | 523 |
| PAH@2014-01-23 | ESI | -0.132% | -10.7% | 553 |
| LLY@2004-01-02 | LLY | 0.118% | 9.6% | 2517 |
| MDCO@2004-01-02 |  | 0.104% | 8.5% | 1320 |
| TDG@2006-03-15 | TDG | 0.101% | 8.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01092 | 199.7% | 2.1815% | 17.7% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.01462 | 47.3% | 0.6911% | 5.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00900 | -64.1% | 0.5770% | 4.7% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.01318 | -39.2% | 0.5164% | 4.2% |  |
| 2014-02-06 | GMCR@2004-01-02 | GMCR | 0.01834 | 26.2% | 0.4812% | 3.9% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.01301 | 35.5% | 0.4620% | 3.8% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00628 | 73.1% | 0.4592% | 3.7% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01009 | -44.1% | -0.4450% | -3.6% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.01456 | 27.8% | 0.4049% | 3.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00571 | 67.6% | 0.3864% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.20 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **23,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
