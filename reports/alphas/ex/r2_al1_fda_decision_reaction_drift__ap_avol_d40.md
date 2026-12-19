# r2_al1_fda_decision_reaction_drift__ap_avol_d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 40.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 289% / 30% / 325% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 4.2% |
| cost-model cost a year | 3.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.88% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.16 |
| residual Sharpe after momentum and reversal | 0.06 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | -0.02 |
| rank IC x 100 | 0.31 | 0.09 |
| IC t-stat | 0.70 | 0.16 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.49 |
| Sharpe, gross, best-net half-life | 0.09 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.06** | 0.12 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.16 | -0.23 | 0.02 | 0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.07 | 0.07 | -0.02 | -0.03 | 0.05 | -0.01 | 0.03 | 0.07 | -0.05 | -0.02 | 0.05 | -0.00 | -0.00 | 0.02 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.16 | -1.98% | 0.83% | 6.6% |
| 2 | -0.26 | -0.14 | -1.75% | 0.69% | 5.4% |
| 5 | -0.16 | -0.06 | -1.13% | 0.59% | 4.7% |
| 10 | -0.17 | -0.07 | -1.21% | 0.57% | 4.5% |
| 20 | -0.18 | -0.10 | -1.48% | 0.53% | 4.2% |
| 40 | -0.04 | 0.04 | -0.38% | 0.55% | 4.3% |
| 60 | 0.00 | 0.09 | 0.02% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.24 | 0.21 | -0.01 | 0.24 | 0.32 | 0.33 | 0.19 | 0.01 | 0.29 | 0.57 | 0.56 | 0.67 | 0.74 | 0.84 | 0.64 | 0.71 | 0.72 | 0.60 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.30 | 0.67 | 0.56 | 1.43 | 1.32 | 0.67 | 0.56 |
| 2013 | -5.87 | -0.12 | -0.20 | -1.85 | -1.90 | -0.12 | -0.20 |
| 2014 | -0.26 | -0.51 | -0.60 | -1.27 | -1.48 | -0.51 | -0.60 |
| 2015 | -1.19 | 1.49 | 1.39 | -0.92 | -1.09 | 1.49 | 1.39 |
| 2016 | 2.10 | -0.20 | -0.29 | 1.18 | 1.05 | -0.20 | -0.29 |
| 2017 | 1.40 | 0.53 | 0.41 | -0.32 | -0.51 | 0.53 | 0.41 |
| 2018 | 0.21 | -1.36 | -1.49 | 0.26 | 0.07 | -1.36 | -1.49 |
| 2019 | 0.42 | -0.86 | -0.92 | -0.68 | -0.81 | -0.86 | -0.92 |
| 2020 | 0.74 | 2.09 | 2.00 | 0.28 | 0.13 | 2.09 | 2.00 |
| 2021 | -1.27 | -0.74 | -0.83 | -1.19 | -1.36 | -0.74 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: 289% of the gross P&L (30% of the absolute contributions); top 10 names: 325%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.64% against 0.78%).
- Against the market: long side -0.11% a year (Sharpe -0.01), short side 0.88% (Sharpe 0.10; positive = its names lagged the market); long share -14%. Raw: long 7.14%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 167% | 1.31% | 0.29 | 0.19 |
| mid | -376% | -2.95% | -0.51 | 0.25 |
| high | 309% | 2.42% | 0.44 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | -1.461% | -186.4% | 488 |
| KERX@2004-01-02 | KERX | 1.083% | 138.2% | 783 |
| EXEL@2004-01-02 | EXEL | 0.923% | 117.8% | 1494 |
| REGN@2004-01-02 | REGN | 0.819% | 104.6% | 2315 |
| PCYC@2004-01-02 |  | 0.671% | 85.6% | 714 |
| EGRX@2014-02-12 | EGRX | -0.630% | -80.4% | 1576 |
| VRTX@2004-01-02 | VRTX | 0.604% | 77.1% | 2315 |
| GKOS@2015-06-25 | GKOS | 0.587% | 74.9% | 1283 |
| KPTI@2013-11-06 | KPTI | -0.567% | -72.3% | 1591 |
| IMMU@2004-01-02 |  | 0.516% | 65.8% | 403 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06668 | 55.4% | 3.6915% | 47.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03180 | 98.0% | 3.1164% | 39.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.04814 | 61.9% | 2.9801% | 38.1% |  |
| 2020-03-17 | BPMC@2015-04-30 | BPMC | 0.14535 | 20.1% | 2.9185% | 37.3% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.16151 | -17.4% | -2.8139% | -35.9% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.16205 | 16.2% | 2.6260% | 33.5% |  |
| 2014-01-07 | PCYC@2004-01-02 | PCYC | 0.11699 | 19.8% | 2.3206% | 29.6% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.12226 | -19.0% | -2.3185% | -29.6% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.04124 | 55.9% | -2.3065% | -29.5% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.05932 | 38.3% | 2.2744% | 29.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 6% of the gross P&L (41% of the absolute contributions); top 10 names: 119%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.77% against -1.04%).
- Against the market: long side -0.72% a year (Sharpe -0.11), short side -0.33% (Sharpe -0.05; positive = its names lagged the market); long share 68%. Raw: long 2.78%, short -3.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | -0.66% | -0.18 | 0.09 |
| mid | 147% | -1.53% | -0.37 | 0.10 |
| high | -111% | 1.15% | 0.27 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BPMC@2015-04-30 | BPMC | -0.677% | 65.1% | 365 |
| HRTX@2014-01-23 | HRTX | -0.675% | 65.0% | 855 |
| EPZM@2013-05-31 | EPZM | 0.529% | -50.9% | 883 |
| REGN@2004-01-02 | REGN | 0.469% | -45.1% | 1106 |
| RDUS@2014-06-06 | RDUS | -0.456% | 43.9% | 869 |
| EOLS@2018-02-08 | EOLS | -0.446% | 42.9% | 106 |
| SGEN@2004-01-02 | SGEN | 0.423% | -40.7% | 1106 |
| ANAC@2010-11-24 |  | -0.392% | 37.7% | 145 |
| AUPH@2014-09-02 | AUPH | -0.390% | 37.5% | 504 |
| ESPR@2013-06-26 | ESPR | 0.376% | -36.2% | 905 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.19680 | -13.0% | 2.5629% | -24.7% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.12109 | 20.6% | -2.4903% | 24.0% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.12091 | -20.3% | 2.4547% | -23.6% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.11928 | -18.5% | 2.2090% | -21.3% |  |
| 2019-01-07 | CHRS@2014-11-06 | CHRS | -0.11908 | 18.2% | -2.1701% | 20.9% |  |
| 2014-01-07 | PCYC@2004-01-02 | PCYC | 0.10240 | 19.8% | 2.0312% | -19.6% |  |
| 2020-12-03 | RYTM@2017-10-05 | RYTM | 0.20135 | -9.4% | -1.9002% | 18.3% |  |
| 2012-11-16 | REGN@2004-01-02 | REGN | -0.17568 | 10.7% | -1.8768% | 18.1% |  |
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.11931 | -15.7% | 1.8752% | -18.1% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.13650 | 13.7% | 1.8678% | -18.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.77 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **75,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
