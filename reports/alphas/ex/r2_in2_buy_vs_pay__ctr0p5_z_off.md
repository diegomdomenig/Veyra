# r2_in2_buy_vs_pay__ctr0p5_z_off

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, officers only, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.33 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.32 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 33% / -18% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.63 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / 1.00% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.17 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.28 | 0.04 |
| residual Sharpe after momentum and reversal | 0.33 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.14 |
| rank IC x 100 | -0.42 | -0.20 |
| IC t-stat | -2.63 | -1.56 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.12 |
| Sharpe, gross, best-net half-life | 0.36 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.40 | **0.33** | 0.17 | -0.03 | 0.10 |
| unsmoothed (h0) | 0.28 | 0.22 | 0.15 | -0.03 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.14 | 0.11 | 0.04 | -0.02 | -0.00 | 0.34 | 0.02 | 0.27 | 0.06 | -0.19 | -0.27 | -0.22 | -0.30 | 0.16 | 0.22 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.28 | -0.53% | 0.98% | 7.8% |
| 2 | -0.02 | 0.37 | -0.06% | 0.74% | 5.8% |
| 5 | 0.05 | 0.39 | 0.12% | 0.63% | 5.0% |
| 10 | 0.09 | 0.40 | 0.22% | 0.55% | 4.3% |
| 20 | 0.09 | 0.38 | 0.22% | 0.46% | 3.7% |
| 40 | 0.09 | 0.36 | 0.21% | 0.39% | 3.1% |
| 60 | 0.09 | 0.36 | 0.21% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.41 | -0.39 | -0.35 | -0.36 | -0.35 | -0.39 | -0.43 | -0.41 | -0.40 | -0.46 | -0.42 | -0.40 | -0.43 | -0.44 | -0.43 | -0.44 | -0.46 | -0.46 | -0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.46 | 0.81 | 0.42 | 0.72 | 0.12 | -0.44 | -0.76 |
| 2013 | -0.30 | 0.19 | -0.18 | 0.29 | -0.24 | -0.11 | -0.46 |
| 2014 | -0.47 | 1.00 | 0.70 | 0.86 | 0.40 | 1.22 | 0.93 |
| 2015 | -0.70 | 0.55 | 0.24 | 0.39 | -0.09 | 0.70 | 0.45 |
| 2016 | -0.03 | -0.03 | -0.36 | -0.72 | -1.21 | -0.22 | -0.47 |
| 2017 | -0.17 | 0.46 | 0.15 | 1.22 | 0.72 | 0.20 | -0.07 |
| 2018 | -0.31 | -0.06 | -0.38 | -0.04 | -0.57 | -0.36 | -0.61 |
| 2019 | -0.67 | -1.43 | -1.77 | -1.66 | -2.18 | -0.76 | -1.06 |
| 2020 | -0.48 | 1.08 | 0.80 | 0.61 | 0.18 | 1.40 | 1.17 |
| 2021 | -0.63 | 1.09 | 0.80 | 0.88 | 0.46 | 1.23 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.40

- Top 1% of name-days: -54% of the gross P&L (33% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.79% against 1.02%).
- Against the market: long side -0.11% a year (Sharpe -0.05), short side 1.12% (Sharpe 0.35; positive = its names lagged the market); long share -11%. Raw: long 7.77%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.33% | 0.20 | 0.36 |
| mid | 8% | 0.08% | 0.04 | 0.34 |
| high | 59% | 0.60% | 0.48 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.164% | 16.1% | 1302 |
| VRX@2004-01-02 | BHC | -0.143% | -14.1% | 2517 |
| REXX@2007-07-25 | REXX | 0.124% | 12.2% | 839 |
| ENPH@2012-03-30 | ENPH | -0.120% | -11.8% | 989 |
| FOSL@2004-01-02 | FOSL | -0.117% | -11.5% | 2053 |
| AAVL@2014-07-31 | ADVM | 0.103% | 10.1% | 650 |
| TROX@2012-06-18 | TROX | -0.102% | -10.0% | 1658 |
| OFG@2004-01-02 | OFG | -0.098% | -9.7% | 2517 |
| MDCO@2004-01-02 |  | 0.087% | 8.6% | 2034 |
| NOVA@2019-07-25 | NOVA | -0.084% | -8.2% | 315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01168 | -62.3% | 0.7275% | 7.2% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01032 | -59.5% | 0.6144% | 6.1% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01112 | 51.3% | 0.5701% | 5.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00634 | 87.7% | -0.5562% | -5.5% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00875 | -54.9% | 0.4802% | 4.7% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | -0.01521 | -30.6% | 0.4651% | 4.6% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00745 | 62.1% | -0.4629% | -4.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00701 | -64.1% | 0.4497% | 4.4% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00984 | -42.0% | -0.4136% | -4.1% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00618 | 66.2% | -0.4089% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -135% of the gross P&L (36% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.44% against 0.70%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 0.72% (Sharpe 0.22; positive = its names lagged the market); long share -4%. Raw: long 7.85%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.23% | 0.13 | 0.36 |
| mid | 31% | 0.22% | 0.12 | 0.34 |
| high | 36% | 0.26% | 0.20 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.139% | 19.8% | 1302 |
| VRX@2004-01-02 | BHC | -0.127% | -18.1% | 2517 |
| AAVL@2014-07-31 | ADVM | 0.124% | 17.7% | 650 |
| REXX@2007-07-25 | REXX | 0.123% | 17.6% | 839 |
| ENPH@2012-03-30 | ENPH | -0.119% | -17.1% | 989 |
| MAXR@2017-10-10 | MAXR | -0.107% | -15.2% | 756 |
| IPOA@2017-09-29 | SPCE | -0.102% | -14.6% | 545 |
| XON@2013-08-08 |  | 0.099% | 14.1% | 1343 |
| MDCO@2004-01-02 |  | 0.095% | 13.5% | 2034 |
| OFG@2004-01-02 | OFG | -0.093% | -13.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01248 | -62.3% | 0.7774% | 11.1% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | -0.01456 | -30.6% | 0.4452% | 6.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00641 | -64.1% | 0.4112% | 5.9% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00971 | -42.0% | -0.4080% | -5.8% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | -0.01136 | 35.7% | -0.4053% | -5.8% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00636 | -61.3% | 0.3898% | 5.6% |  |
| 2021-07-28 | AUPH@2014-09-02 | AUPH | 0.01600 | 23.8% | 0.3812% | 5.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00590 | 62.1% | -0.3665% | -5.2% |  |
| 2021-08-06 | ACXM@2004-01-02 | RAMP | -0.01639 | 22.3% | -0.3647% | -5.2% |  |
| 2021-06-22 | TDSC@2004-01-02 | DDD | -0.01277 | 27.7% | -0.3534% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.31 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **23,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
