# r2_in2_buy_vs_pay__ctr0p5_z_mcap

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, only purchases with a market cap at K-1 (IN1's event set), decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 170% / 24% / 75% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.45 |
| residual Sharpe after momentum and reversal | 0.62 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.66 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.29 | -0.43 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.41 |
| Sharpe, gross, best-net half-life | 0.65 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.62** | -0.02 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.52 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.03 | -0.07 | 0.04 | 0.00 | -0.04 | -0.07 | 0.02 | 0.03 | 0.06 | -0.01 | -0.02 | 0.02 | -0.02 | 0.02 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.51 | -0.25% | 0.99% | 7.9% |
| 2 | -0.00 | 0.51 | -0.01% | 0.74% | 5.9% |
| 5 | 0.09 | 0.54 | 0.17% | 0.63% | 5.0% |
| 10 | 0.18 | 0.59 | 0.34% | 0.55% | 4.3% |
| 20 | 0.23 | 0.61 | 0.43% | 0.46% | 3.6% |
| 40 | 0.27 | 0.61 | 0.48% | 0.38% | 3.0% |
| 60 | 0.31 | 0.65 | 0.55% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.06 | -0.06 | -0.06 | -0.04 | -0.03 | -0.06 | -0.08 | -0.09 | -0.09 | -0.10 | -0.12 | -0.11 | -0.15 | -0.15 | -0.21 | -0.22 | -0.21 | -0.24 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.17 | -0.09 | 0.06 | -0.52 | 0.17 | -0.09 |
| 2013 | -0.11 | -0.86 | -1.22 | -0.05 | -0.72 | -0.86 | -1.22 |
| 2014 | 0.08 | 0.65 | 0.26 | 0.21 | -0.48 | 0.65 | 0.26 |
| 2015 | -0.27 | 0.66 | 0.32 | -0.35 | -0.99 | 0.66 | 0.32 |
| 2016 | -0.16 | 2.44 | 2.09 | 1.18 | 0.57 | 2.44 | 2.09 |
| 2017 | 0.31 | 0.35 | -0.02 | 1.53 | 0.87 | 0.35 | -0.02 |
| 2018 | -0.26 | -0.80 | -1.14 | 0.10 | -0.64 | -0.80 | -1.14 |
| 2019 | -0.35 | 1.63 | 1.33 | 1.02 | 0.39 | 1.63 | 1.33 |
| 2020 | 0.15 | 1.70 | 1.36 | 0.92 | 0.32 | 1.70 | 1.36 |
| 2021 | -0.08 | 0.06 | -0.29 | 0.39 | -0.26 | 0.06 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: 170% of the gross P&L (24% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.00% against 1.15%).
- Against the market: long side 0.80% a year (Sharpe 0.38), short side 0.32% (Sharpe 0.19; positive = its names lagged the market); long share 71%. Raw: long 8.69%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.50% | 0.40 | 0.33 |
| mid | 21% | 0.24% | 0.18 | 0.32 |
| high | 35% | 0.41% | 0.45 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.156% | 13.6% | 336 |
| AVII@2004-01-02 | SRPT | 0.135% | 11.8% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.115% | 10.0% | 1595 |
| MNK@2013-07-01 | MNK | 0.110% | 9.6% | 1302 |
| UPWK@2018-10-03 | UPWK | 0.104% | 9.0% | 568 |
| TDG@2006-03-15 | TDG | 0.102% | 8.9% | 2517 |
| LC@2014-12-11 | LC | -0.101% | -8.8% | 819 |
| MDCO@2004-01-02 |  | 0.090% | 7.8% | 2034 |
| FFIN@2004-01-02 | FFIN | 0.087% | 7.6% | 2517 |
| NGM@2019-04-04 | NGM | 0.068% | 5.9% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00709 | 199.7% | 1.4168% | 12.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00495 | 193.5% | 0.9577% | 8.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00660 | -81.2% | -0.5357% | -4.7% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00601 | -64.1% | 0.3852% | 3.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00792 | 47.8% | -0.3787% | -3.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00724 | 48.3% | 0.3498% | 3.0% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00653 | 51.3% | 0.3348% | 2.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00666 | -49.8% | -0.3316% | -2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00373 | 87.7% | -0.3271% | -2.8% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00631 | 45.9% | 0.2899% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 240% of the gross P&L (30% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.99% against 1.00%).
- Against the market: long side 0.46% a year (Sharpe 0.19), short side 0.52% (Sharpe 0.25; positive = its names lagged the market); long share 47%. Raw: long 8.35%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.68% | 0.53 | 0.33 |
| mid | 16% | 0.16% | 0.11 | 0.32 |
| high | 16% | 0.16% | 0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.105% | 10.5% | 692 |
| ARVN@2018-09-27 | ARVN | 0.102% | 10.3% | 525 |
| GTHX@2017-05-17 | GTHX | 0.101% | 10.2% | 861 |
| MDCO@2004-01-02 |  | 0.098% | 9.9% | 2034 |
| KOD@2018-10-04 | KOD | 0.098% | 9.8% | 504 |
| LC@2014-12-11 | LC | -0.092% | -9.2% | 819 |
| AXK@2004-01-02 | AXDX | 0.086% | 8.7% | 1302 |
| AVII@2004-01-02 | SRPT | 0.083% | 8.4% | 2328 |
| MNK@2013-07-01 | MNK | 0.083% | 8.3% | 1302 |
| FFIN@2004-01-02 | FFIN | 0.082% | 8.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00591 | 199.7% | 1.1802% | 11.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00538 | 95.1% | 0.5114% | 5.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00565 | -81.2% | -0.4585% | -4.6% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00658 | -49.6% | -0.3263% | -3.3% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00617 | -49.8% | -0.3071% | -3.1% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00643 | 47.3% | 0.3040% | 3.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00468 | -64.1% | 0.3000% | 3.0% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00565 | -51.4% | -0.2901% | -2.9% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.00733 | -39.2% | 0.2871% | 2.9% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00677 | -42.0% | -0.2845% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.18 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **23,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
