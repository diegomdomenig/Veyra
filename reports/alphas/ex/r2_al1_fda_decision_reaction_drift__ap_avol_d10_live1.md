# r2_al1_fda_decision_reaction_drift__ap_avol_d10_live1

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 10, scored on every session with a live event.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.12 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -131% / 27% / -273% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 4.4% |
| cost-model cost a year | 3.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.23 | -0.27 |
| residual Sharpe after momentum and reversal | -0.07 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.23 |
| rank IC x 100 | 0.22 | 0.02 |
| IC t-stat | 0.44 | 0.04 |
| P&L t-stat, gross, unsmoothed | -0.72 | -0.88 |
| Sharpe, gross, best-net half-life | -0.03 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.07** | 0.08 | 0.07 | 0.00 |
| unsmoothed (h0) | -0.23 | -0.27 | 0.04 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.08 | 0.05 | 0.01 | -0.06 | 0.03 | -0.03 | 0.04 | 0.03 | -0.03 | -0.01 | 0.07 | -0.00 | -0.02 | 0.02 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.23 | -3.62% | 1.40% | 11.1% |
| 2 | -0.59 | -0.45 | -5.47% | 1.18% | 9.4% |
| 5 | -0.53 | -0.41 | -5.11% | 1.02% | 8.1% |
| 10 | -0.44 | -0.33 | -4.14% | 0.85% | 6.8% |
| 20 | -0.61 | -0.51 | -5.68% | 0.75% | 6.0% |
| 40 | -0.44 | -0.35 | -4.08% | 0.65% | 5.1% |
| 60 | -0.13 | -0.03 | -1.05% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.56 | 0.55 | 0.27 | 0.26 | 0.06 | 0.18 | -0.11 | -0.26 | -0.30 | -0.12 | -0.10 | -0.02 | 0.36 | 0.08 | 0.20 | 0.21 | 0.36 | 0.37 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.07 | 1.05 | 0.94 | -1.02 | -1.18 | 1.05 | 0.94 |
| 2013 | -3.00 | -0.17 | -0.27 | 0.18 | 0.02 | -0.17 | -0.27 |
| 2014 | -0.03 | -1.16 | -1.25 | 0.96 | 0.76 | -1.16 | -1.25 |
| 2015 | -1.26 | 1.34 | 1.20 | -0.84 | -1.03 | 1.34 | 1.20 |
| 2016 | 5.28 | -0.61 | -0.70 | 1.44 | 1.31 | -0.61 | -0.70 |
| 2017 | 0.37 | 0.37 | 0.24 | -0.39 | -0.57 | 0.37 | 0.24 |
| 2018 | 0.06 | -1.02 | -1.13 | -2.28 | -2.50 | -1.02 | -1.13 |
| 2019 | -2.43 | -1.06 | -1.17 | -0.04 | -0.17 | -1.06 | -1.17 |
| 2020 | 2.16 | 1.55 | 1.46 | 0.80 | 0.61 | 1.55 | 1.46 |
| 2021 | -1.48 | -0.83 | -0.93 | -0.50 | -0.65 | -0.83 | -0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: -131% of the gross P&L (27% of the absolute contributions); top 10 names: -273%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.88% against -0.23%).
- Against the market: long side -0.54% a year (Sharpe -0.06), short side 0.29% (Sharpe 0.03; positive = its names lagged the market); long share 218%. Raw: long 7.34%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -263% | 0.62% | 0.14 | 0.21 |
| mid | 1165% | -2.74% | -0.51 | 0.25 |
| high | -803% | 1.88% | 0.37 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | -1.235% | 526.1% | 501 |
| ONXX@2004-01-02 |  | 0.691% | -294.1% | 322 |
| VRTX@2004-01-02 | VRTX | 0.648% | -276.0% | 2517 |
| EGRX@2014-02-12 | EGRX | -0.572% | 243.5% | 1661 |
| SGEN@2004-01-02 | SGEN | 0.563% | -239.8% | 2517 |
| EXEL@2004-01-02 | EXEL | 0.562% | -239.2% | 1609 |
| KPTI@2013-11-06 | KPTI | -0.550% | 234.4% | 1694 |
| IMMU@2004-01-02 |  | 0.533% | -226.8% | 445 |
| DYAX@2004-01-02 |  | 0.510% | -217.0% | 538 |
| AVII@2004-01-02 | SRPT | -0.507% | 215.8% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.32752 | -12.4% | -4.0745% | 173.7% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.07828 | 51.3% | 4.0131% | -171.1% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06084 | 55.4% | 3.3681% | -143.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03206 | 98.0% | 3.1412% | -133.9% |  |
| 2014-05-27 | DYAX@2004-01-02 | DYAX | 0.11039 | 27.4% | 3.0273% | -129.1% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.15097 | -19.0% | -2.8629% | 122.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01369 | 199.7% | -2.7346% | 116.6% |  |
| 2020-03-17 | BPMC@2015-04-30 | BPMC | 0.12389 | 20.1% | 2.4875% | -106.1% |  |
| 2020-04-30 | URGN@2017-05-04 | URGN | -0.25882 | -8.9% | 2.2940% | -97.8% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.06403 | -34.0% | 2.1757% | -92.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 58% of the gross P&L (44% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -2.19% against -2.12%).
- Against the market: long side -3.08% a year (Sharpe -0.34), short side 0.98% (Sharpe 0.13; positive = its names lagged the market); long share 146%. Raw: long -0.55%, short -1.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | -1.65% | -0.32 | 0.09 |
| mid | -21% | 0.45% | 0.08 | 0.09 |
| high | 44% | -0.93% | -0.16 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 1.405% | -66.2% | 792 |
| VRX@2004-01-02 | BHC | -0.957% | 45.1% | 1009 |
| BPMC@2015-04-30 | BPMC | -0.840% | 39.6% | 282 |
| DYAX@2004-01-02 | DYAX | -0.806% | 37.9% | 212 |
| KERX@2004-01-02 | KERX | 0.738% | -34.7% | 393 |
| VVUS@2004-01-02 | VVUS | -0.633% | 29.8% | 162 |
| ARWR@2004-09-03 | ARWR | 0.556% | -26.2% | 660 |
| PFE@2004-01-02 | PFE | 0.535% | -25.2% | 1009 |
| VNDA@2006-04-12 | VNDA | -0.496% | 23.4% | 920 |
| PRTK@2014-10-31 | PRTK | -0.457% | 21.5% | 301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-28 | VRX@2004-01-02 | VRX | 0.44116 | -13.9% | -6.1514% | 29.0% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.45322 | -12.4% | -5.6383% | 26.6% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.33373 | 15.7% | 5.2329% | -24.7% |  |
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.43952 | 11.9% | 5.2170% | -24.6% |  |
| 2020-12-03 | RYTM@2017-10-05 | RYTM | 0.44839 | -9.4% | -4.2317% | 19.9% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.22616 | -18.5% | 4.1881% | -19.7% |  |
| 2015-12-15 | EGRX@2014-02-12 | EGRX | 0.44565 | 9.0% | 4.0098% | -18.9% |  |
| 2020-02-27 | ESPR@2013-06-26 | ESPR | -0.47289 | -8.3% | 3.9373% | -18.6% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.23983 | 16.2% | -3.8920% | 18.3% |  |
| 2018-10-03 | INSM@2004-01-02 | INSM | -0.39129 | 9.9% | -3.8884% | 18.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.38 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **18,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
