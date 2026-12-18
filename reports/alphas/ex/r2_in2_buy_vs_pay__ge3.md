# r2_in2_buy_vs_pay__ge3

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); 1 per purchase of at least three years of equity pay (r >= 3), decayed over 60 sessions.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 383% / 26% / 106% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / -0.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.62 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.45 |
| residual Sharpe after momentum and reversal | 0.51 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.54 |
| rank IC x 100 | 0.15 | 0.04 |
| IC t-stat | 1.03 | 0.37 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.36 |
| Sharpe, gross, best-net half-life | 0.48 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.51** | -0.09 | 0.03 | 0.04 |
| unsmoothed (h0) | 0.36 | 0.37 | -0.07 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.12 | -0.02 | -0.11 | 0.07 | 0.04 | -0.16 | -0.10 | -0.11 | -0.01 | 0.15 | 0.12 | 0.06 | 0.13 | -0.08 | 0.08 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.36 | -0.18% | 0.84% | 6.7% |
| 2 | -0.03 | 0.31 | -0.07% | 0.61% | 4.8% |
| 5 | 0.01 | 0.31 | 0.01% | 0.53% | 4.2% |
| 10 | 0.07 | 0.35 | 0.17% | 0.47% | 3.8% |
| 20 | 0.11 | 0.38 | 0.28% | 0.41% | 3.3% |
| 40 | 0.16 | 0.42 | 0.36% | 0.35% | 2.8% |
| 60 | 0.22 | 0.48 | 0.48% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.10 | 0.09 | 0.08 | 0.05 | 0.04 | 0.05 | -0.01 | -0.01 | 0.01 | -0.02 | -0.01 | -0.04 | -0.04 | -0.08 | -0.11 | -0.10 | -0.13 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 0.20 | 0.01 | -0.25 | -0.58 | 0.20 | 0.01 |
| 2013 | 0.41 | 0.21 | -0.10 | 0.76 | 0.26 | 0.21 | -0.10 |
| 2014 | 0.45 | -0.13 | -0.48 | -0.48 | -1.05 | -0.13 | -0.48 |
| 2015 | 0.30 | 0.07 | -0.18 | -0.89 | -1.30 | 0.07 | -0.18 |
| 2016 | -0.30 | 2.18 | 1.87 | 2.20 | 1.77 | 2.18 | 1.87 |
| 2017 | 0.36 | -1.15 | -1.46 | -0.20 | -0.66 | -1.15 | -1.46 |
| 2018 | -0.03 | -1.08 | -1.38 | -0.41 | -0.88 | -1.08 | -1.38 |
| 2019 | 0.37 | 2.09 | 1.87 | 1.01 | 0.60 | 2.09 | 1.87 |
| 2020 | 0.04 | 1.08 | 0.84 | 1.01 | 0.62 | 1.08 | 0.84 |
| 2021 | -0.65 | 0.67 | 0.38 | 0.59 | 0.17 | 0.67 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 383% of the gross P&L (26% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.81% against 1.06%).
- Against the market: long side 1.22% a year (Sharpe 0.52), short side -0.19% (Sharpe -0.17; positive = its names lagged the market); long share 119%. Raw: long 9.11%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.33% | 0.23 | 0.31 |
| mid | 42% | 0.44% | 0.30 | 0.32 |
| high | 27% | 0.28% | 0.27 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.205% | 19.4% | 336 |
| AVII@2004-01-02 | SRPT | 0.172% | 16.3% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.164% | 15.5% | 1595 |
| UPWK@2018-10-03 | UPWK | 0.145% | 13.7% | 568 |
| TDG@2006-03-15 | TDG | 0.140% | 13.2% | 2517 |
| MDCO@2004-01-02 |  | 0.113% | 10.7% | 2034 |
| CD@2004-01-02 | CAR | 0.100% | 9.4% | 2517 |
| TROX@2012-06-18 | TROX | -0.095% | -8.9% | 1658 |
| LGF@2004-01-02 | LGF.A | 0.093% | 8.8% | 2496 |
| GMCR@2004-01-02 |  | 0.087% | 8.3% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00949 | 199.7% | 1.8963% | 18.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00715 | 193.5% | 1.3826% | 13.1% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01011 | 51.3% | 0.5183% | 4.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01010 | 48.3% | 0.4877% | 4.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00421 | 112.2% | 0.4724% | 4.5% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00899 | -49.8% | -0.4475% | -4.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00472 | 87.3% | 0.4122% | 3.9% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00911 | 43.6% | 0.3969% | 3.8% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00968 | -36.0% | -0.3486% | -3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00201 | 171.6% | 0.3442% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 615% of the gross P&L (37% of the absolute contributions); top 10 names: 133%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.01% against 0.91%).
- Against the market: long side 0.93% a year (Sharpe 0.32), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 104%. Raw: long 8.81%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.20% | 0.13 | 0.30 |
| mid | 21% | 0.19% | 0.11 | 0.32 |
| high | 57% | 0.52% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.186% | 20.5% | 2328 |
| KOD@2018-10-04 | KOD | 0.181% | 19.9% | 504 |
| MDCO@2004-01-02 |  | 0.162% | 17.8% | 2034 |
| BLNK@2018-02-14 | BLNK | 0.155% | 17.1% | 336 |
| AXK@2004-01-02 | AXDX | 0.143% | 15.8% | 1302 |
| UPWK@2018-10-03 | UPWK | 0.140% | 15.5% | 568 |
| TASR@2004-01-02 | AXON | 0.124% | 13.6% | 2266 |
| REXX@2007-07-25 | REXX | -0.123% | -13.5% | 839 |
| TCBI@2004-01-02 | TCBI | 0.121% | 13.3% | 2517 |
| GTHX@2017-05-17 | GTHX | 0.120% | 13.2% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01058 | 199.7% | 2.1137% | 23.3% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.01257 | 43.6% | 0.5478% | 6.0% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00983 | -49.6% | -0.4875% | -5.4% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.01017 | 46.6% | 0.4735% | 5.2% |  |
| 2012-11-02 | ACTV@2011-05-25 | ACTV | 0.01092 | -41.7% | -0.4547% | -5.0% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01059 | -37.9% | -0.4016% | -4.4% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00948 | -42.0% | -0.3984% | -4.4% |  |
| 2019-12-09 | FATE@2013-10-01 | FATE | 0.00949 | 41.3% | 0.3924% | 4.3% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00779 | -49.8% | -0.3874% | -4.3% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.01081 | 35.5% | 0.3837% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.29 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **22,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
