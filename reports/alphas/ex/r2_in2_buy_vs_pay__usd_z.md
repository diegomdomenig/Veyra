# r2_in2_buy_vs_pay__usd_z

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); control for the pay scale: the same signed form with a fixed $200,000 in place of PAY, ln((1 + value / $200,000) / 1.5) (ln(1 + ...) capped at ln 6), decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 391% / 29% / 85% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.39 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.26 | 0.33 |
| residual Sharpe after momentum and reversal | 0.26 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.39 |
| rank IC x 100 | -0.06 | 0.06 |
| IC t-stat | -0.45 | 0.55 |
| P&L t-stat, gross, unsmoothed | 0.83 | 1.04 |
| Sharpe, gross, best-net half-life | 0.25 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.10 |
| best-net half-life | 20 | 60 |
| style R² | 0.13 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.26** | -0.09 | 0.06 | 0.05 |
| unsmoothed (h0) | 0.26 | 0.26 | -0.09 | 0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.13 | -0.08 | -0.06 | 0.02 | 0.12 | -0.26 | -0.13 | -0.13 | -0.04 | 0.16 | 0.13 | 0.11 | 0.17 | -0.08 | 0.13 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.26 | -0.71% | 0.96% | 7.7% |
| 2 | -0.35 | 0.14 | -0.69% | 0.72% | 5.7% |
| 5 | -0.28 | 0.15 | -0.56% | 0.61% | 4.8% |
| 10 | -0.17 | 0.22 | -0.34% | 0.53% | 4.2% |
| 20 | -0.11 | 0.25 | -0.22% | 0.44% | 3.5% |
| 40 | -0.13 | 0.20 | -0.24% | 0.37% | 2.9% |
| 60 | -0.13 | 0.19 | -0.25% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.09 | -0.11 | -0.14 | -0.13 | -0.13 | -0.11 | -0.12 | -0.13 | -0.13 | -0.13 | -0.14 | -0.12 | -0.14 | -0.15 | -0.13 | -0.15 | -0.14 | -0.16 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.42 | -1.03 | -0.42 | -1.03 | 0.36 | 0.02 |
| 2013 | 0.36 | 1.12 | 0.35 | 1.12 | 0.35 | 1.25 | 0.81 |
| 2014 | -0.03 | 0.53 | -0.23 | 0.53 | -0.23 | 1.11 | 0.65 |
| 2015 | 0.20 | -1.16 | -1.85 | -1.16 | -1.85 | -0.38 | -0.79 |
| 2016 | 0.20 | 1.36 | 0.78 | 1.36 | 0.78 | 1.83 | 1.44 |
| 2017 | -0.44 | 0.57 | -0.06 | 0.57 | -0.06 | 0.22 | -0.15 |
| 2018 | -0.48 | -0.40 | -1.09 | -0.40 | -1.09 | -1.25 | -1.64 |
| 2019 | -0.09 | 1.44 | 0.79 | 1.44 | 0.79 | 1.57 | 1.22 |
| 2020 | -0.45 | -0.06 | -0.52 | -0.06 | -0.52 | -0.35 | -0.63 |
| 2021 | 0.37 | -0.10 | -0.65 | -0.10 | -0.65 | -1.10 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 391% of the gross P&L (29% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.53% against 0.51%).
- Against the market: long side 0.29% a year (Sharpe 0.12), short side 0.20% (Sharpe 0.13; positive = its names lagged the market); long share 59%. Raw: long 8.17%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.05% | -0.04 | 0.30 |
| mid | 129% | 0.66% | 0.50 | 0.31 |
| high | -19% | -0.10% | -0.07 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.124% | 24.5% | 2517 |
| AVII@2004-01-02 | SRPT | 0.105% | 20.7% | 2328 |
| KOD@2018-10-04 | KOD | 0.099% | 19.4% | 504 |
| MDCO@2004-01-02 |  | 0.098% | 19.2% | 2034 |
| GTHX@2017-05-17 | GTHX | 0.095% | 18.7% | 861 |
| LC@2014-12-11 | LC | -0.091% | -17.8% | 819 |
| TDG@2006-03-15 | TDG | 0.079% | 15.5% | 2517 |
| CRR@2004-01-02 | CRR | -0.077% | -15.2% | 1721 |
| SGEN@2004-01-02 | SGEN | 0.077% | 15.1% | 2517 |
| MTDR@2012-02-02 | MTDR | -0.076% | -15.0% | 1992 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00548 | 199.7% | 1.0945% | 21.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00353 | 95.1% | 0.3353% | 6.6% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00627 | -49.8% | -0.3121% | -6.2% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.00813 | -37.9% | -0.3083% | -6.1% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00532 | -52.5% | -0.2794% | -5.5% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | 0.00686 | -40.6% | -0.2790% | -5.5% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00549 | -49.6% | -0.2726% | -5.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00568 | 47.8% | -0.2718% | -5.4% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.00730 | -37.1% | -0.2710% | -5.3% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00569 | 46.6% | 0.2649% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.22 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **23,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
