# r2_in2_buy_vs_pay__ctr0p3_z

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.3, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 307% / 21% / 84% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.40 |
| residual Sharpe after momentum and reversal | 0.54 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.55 |
| rank IC x 100 | 0.15 | 0.02 |
| IC t-stat | 1.29 | 0.18 |
| P&L t-stat, gross, unsmoothed | 1.05 | 1.19 |
| Sharpe, gross, best-net half-life | 0.45 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.54** | -0.12 | 0.03 | 0.10 |
| unsmoothed (h0) | 0.35 | 0.40 | -0.10 | 0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.12 | -0.12 | -0.10 | 0.06 | -0.00 | -0.28 | -0.08 | -0.15 | -0.02 | 0.23 | 0.18 | 0.14 | 0.22 | -0.13 | 0.15 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.35 | -0.49% | 0.91% | 7.2% |
| 2 | -0.20 | 0.28 | -0.39% | 0.68% | 5.4% |
| 5 | -0.13 | 0.30 | -0.25% | 0.58% | 4.6% |
| 10 | -0.05 | 0.35 | -0.09% | 0.50% | 4.0% |
| 20 | 0.01 | 0.38 | 0.03% | 0.43% | 3.4% |
| 40 | 0.07 | 0.41 | 0.12% | 0.36% | 2.8% |
| 60 | 0.12 | 0.45 | 0.21% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.12 | 0.13 | 0.11 | 0.12 | 0.13 | 0.10 | 0.09 | 0.09 | 0.09 | 0.12 | 0.08 | 0.09 | 0.07 | 0.07 | 0.03 | 0.02 | 0.02 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.33 | 0.06 | -0.13 | -0.69 | 0.33 | 0.06 |
| 2013 | 0.24 | -0.40 | -0.77 | 0.29 | -0.36 | -0.40 | -0.77 |
| 2014 | 0.35 | 0.03 | -0.38 | -0.07 | -0.73 | 0.03 | -0.38 |
| 2015 | -0.10 | -0.05 | -0.37 | -0.92 | -1.50 | -0.05 | -0.37 |
| 2016 | -0.31 | 2.92 | 2.55 | 1.61 | 1.01 | 2.92 | 2.55 |
| 2017 | 0.52 | 0.01 | -0.38 | 1.18 | 0.53 | 0.01 | -0.38 |
| 2018 | -0.02 | -1.09 | -1.46 | -0.04 | -0.73 | -1.09 | -1.46 |
| 2019 | 0.23 | 2.11 | 1.80 | 1.51 | 0.84 | 2.11 | 1.80 |
| 2020 | 0.41 | 0.52 | 0.22 | 0.00 | -0.50 | 0.52 | 0.22 |
| 2021 | -0.14 | -0.09 | -0.43 | 0.35 | -0.24 | -0.09 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: 307% of the gross P&L (21% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.72% against 0.79%).
- Against the market: long side 0.68% a year (Sharpe 0.32), short side 0.08% (Sharpe 0.07; positive = its names lagged the market); long share 90%. Raw: long 8.56%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.47% | 0.40 | 0.33 |
| mid | 28% | 0.22% | 0.18 | 0.32 |
| high | 13% | 0.10% | 0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.150% | 19.0% | 336 |
| AVII@2004-01-02 | SRPT | 0.127% | 16.1% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.101% | 12.9% | 1595 |
| UPWK@2018-10-03 | UPWK | 0.100% | 12.7% | 568 |
| TDG@2006-03-15 | TDG | 0.093% | 11.8% | 2517 |
| FFIN@2004-01-02 | FFIN | 0.090% | 11.4% | 2517 |
| MDCO@2004-01-02 |  | 0.083% | 10.6% | 2034 |
| GME@2004-01-02 | GME | -0.082% | -10.4% | 2285 |
| CD@2004-01-02 | CAR | 0.077% | 9.8% | 2517 |
| LC@2014-12-11 | LC | -0.074% | -9.4% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00654 | 199.7% | 1.3053% | 16.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00439 | 193.5% | 0.8496% | 10.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00601 | -81.2% | -0.4882% | -6.2% | yes |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00697 | 48.3% | 0.3364% | 4.3% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00629 | 51.3% | 0.3227% | 4.1% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00615 | -49.8% | -0.3060% | -3.9% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00577 | -50.5% | -0.2915% | -3.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00376 | 71.9% | 0.2702% | 3.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00405 | -64.1% | 0.2598% | 3.3% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00557 | 45.9% | 0.2557% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 460% of the gross P&L (27% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.78% against 0.67%).
- Against the market: long side 0.38% a year (Sharpe 0.15), short side 0.27% (Sharpe 0.17; positive = its names lagged the market); long share 58%. Raw: long 8.26%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 0.69% | 0.58 | 0.33 |
| mid | -12% | -0.08% | -0.06 | 0.32 |
| high | 9% | 0.06% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.100% | 15.0% | 525 |
| KOD@2018-10-04 | KOD | 0.098% | 14.7% | 504 |
| MDCO@2004-01-02 |  | 0.093% | 14.0% | 2034 |
| GTHX@2017-05-17 | GTHX | 0.089% | 13.4% | 861 |
| REXX@2007-07-25 | REXX | -0.087% | -13.1% | 839 |
| AXK@2004-01-02 | AXDX | 0.084% | 12.5% | 1302 |
| AVII@2004-01-02 | SRPT | 0.082% | 12.3% | 2328 |
| MDCA@2004-01-02 | MDCA | 0.081% | 12.1% | 692 |
| FFIN@2004-01-02 | FFIN | 0.079% | 11.9% | 2517 |
| SM@2004-01-02 | SM | -0.079% | -11.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00544 | 199.7% | 1.0865% | 16.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00561 | 95.1% | 0.5331% | 8.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00527 | -81.2% | -0.4280% | -6.4% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00608 | -49.6% | -0.3015% | -4.5% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00584 | -49.8% | -0.2907% | -4.4% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00614 | 47.3% | 0.2901% | 4.4% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00551 | -51.4% | -0.2833% | -4.3% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00568 | 46.6% | 0.2646% | 4.0% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00629 | -42.0% | -0.2644% | -4.0% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.00678 | -37.9% | -0.2573% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.29 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **23,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
