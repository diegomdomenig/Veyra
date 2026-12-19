# r2_al1_fda_decision_reaction_drift__ap_avol_d10_live1

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 10, scored on every session with a live event.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.16 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 27% / -76% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 4.5% |
| cost-model cost a year | 3.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.83% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.31 |
| residual Sharpe after momentum and reversal | -0.14 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.25 |
| rank IC x 100 | 0.11 | 0.05 |
| IC t-stat | 0.23 | 0.09 |
| P&L t-stat, gross, unsmoothed | -0.87 | -1.00 |
| Sharpe, gross, best-net half-life | -0.10 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.10 | **-0.14** | 0.07 | 0.08 | 0.00 |
| unsmoothed (h0) | -0.28 | -0.32 | 0.04 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.09 | 0.06 | 0.00 | -0.06 | 0.03 | -0.03 | 0.04 | 0.04 | -0.03 | -0.01 | 0.08 | 0.00 | -0.02 | 0.02 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.28 | -4.11% | 1.42% | 11.3% |
| 2 | -0.64 | -0.50 | -6.03% | 1.21% | 9.6% |
| 5 | -0.59 | -0.47 | -5.72% | 1.03% | 8.2% |
| 10 | -0.58 | -0.47 | -5.36% | 0.85% | 6.8% |
| 20 | -0.70 | -0.59 | -6.46% | 0.76% | 6.0% |
| 40 | -0.50 | -0.40 | -4.58% | 0.65% | 5.2% |
| 60 | -0.20 | -0.10 | -1.60% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.45 | 0.48 | 0.20 | 0.25 | 0.08 | 0.14 | -0.12 | -0.26 | -0.30 | -0.12 | -0.08 | -0.10 | 0.30 | -0.05 | 0.09 | 0.17 | 0.29 | 0.34 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.11 | 1.05 | 0.94 | -1.02 | -1.18 | 1.05 | 0.94 |
| 2013 | -2.89 | -0.16 | -0.26 | 0.15 | -0.00 | -0.16 | -0.26 |
| 2014 | -0.01 | -1.50 | -1.59 | 0.35 | 0.15 | -1.50 | -1.59 |
| 2015 | -1.76 | 1.26 | 1.12 | -0.69 | -0.86 | 1.26 | 1.12 |
| 2016 | 5.28 | -0.74 | -0.83 | 1.44 | 1.31 | -0.74 | -0.83 |
| 2017 | 0.37 | 0.31 | 0.19 | -0.39 | -0.57 | 0.31 | 0.19 |
| 2018 | 0.06 | -1.02 | -1.13 | -2.28 | -2.50 | -1.02 | -1.13 |
| 2019 | -2.43 | -1.06 | -1.17 | -0.04 | -0.17 | -1.06 | -1.17 |
| 2020 | 2.16 | 1.55 | 1.46 | 0.80 | 0.61 | 1.55 | 1.46 |
| 2021 | -1.78 | -0.87 | -0.96 | -0.55 | -0.71 | -0.87 | -0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.10

- Top 1% of name-days: 5% of the gross P&L (27% of the absolute contributions); top 10 names: -76%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -1.16% against -0.79%).
- Against the market: long side -0.83% a year (Sharpe -0.09), short side 0.03% (Sharpe 0.00; positive = its names lagged the market); long share 103%. Raw: long 7.05%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -49% | 0.39% | 0.09 | 0.21 |
| mid | 374% | -2.96% | -0.54 | 0.26 |
| high | -225% | 1.78% | 0.35 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | -1.237% | 156.5% | 501 |
| ONXX@2004-01-02 |  | 0.691% | -87.4% | 322 |
| VRTX@2004-01-02 | VRTX | 0.640% | -81.0% | 2517 |
| SGEN@2004-01-02 | SGEN | 0.563% | -71.3% | 2517 |
| EGRX@2014-02-12 | EGRX | -0.553% | 69.9% | 1661 |
| KPTI@2013-11-06 | KPTI | -0.544% | 68.8% | 1694 |
| EXEL@2004-01-02 | EXEL | 0.535% | -67.7% | 1609 |
| IMMU@2004-01-02 |  | 0.533% | -67.4% | 445 |
| AVII@2004-01-02 | SRPT | -0.522% | 66.1% | 2328 |
| DYAX@2004-01-02 |  | 0.492% | -62.3% | 538 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.32753 | -12.4% | -4.0746% | 51.6% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.07828 | 51.3% | 4.0133% | -50.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06083 | 55.4% | 3.3676% | -42.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03206 | 98.0% | 3.1413% | -39.8% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.15075 | -19.0% | -2.8589% | 36.2% |  |
| 2014-05-27 | DYAX@2004-01-02 | DYAX | 0.10405 | 27.4% | 2.8535% | -36.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01369 | 199.7% | -2.7345% | 34.6% |  |
| 2020-03-17 | BPMC@2015-04-30 | BPMC | 0.12388 | 20.1% | 2.4874% | -31.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00849 | 281.1% | -2.3861% | 30.2% |  |
| 2020-04-30 | URGN@2017-05-04 | URGN | -0.25882 | -8.9% | 2.2940% | -29.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 59% of the gross P&L (44% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -2.52% against -2.58%).
- Against the market: long side -2.98% a year (Sharpe -0.33), short side 0.42% (Sharpe 0.06; positive = its names lagged the market); long share 116%. Raw: long -0.28%, short -2.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | -1.57% | -0.31 | 0.09 |
| mid | -3% | 0.08% | 0.01 | 0.09 |
| high | 42% | -1.09% | -0.18 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 1.406% | -54.4% | 803 |
| VRX@2004-01-02 | BHC | -0.977% | 37.8% | 1030 |
| DYAX@2004-01-02 | DYAX | -0.950% | 36.8% | 232 |
| BPMC@2015-04-30 | BPMC | -0.839% | 32.5% | 283 |
| KERX@2004-01-02 | KERX | 0.741% | -28.7% | 403 |
| VVUS@2004-01-02 | VVUS | -0.632% | 24.4% | 172 |
| ARWR@2004-09-03 | ARWR | 0.533% | -20.6% | 671 |
| PFE@2004-01-02 | PFE | 0.531% | -20.5% | 1030 |
| VNDA@2006-04-12 | VNDA | -0.496% | 19.2% | 941 |
| PRTK@2014-10-31 | PRTK | -0.457% | 17.7% | 301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-28 | VRX@2004-01-02 | VRX | 0.44116 | -13.9% | -6.1514% | 23.8% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.45322 | -12.4% | -5.6383% | 21.8% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.33373 | 15.7% | 5.2329% | -20.3% |  |
| 2020-12-03 | RYTM@2017-10-05 | RYTM | 0.44839 | -9.4% | -4.2317% | 16.4% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.22616 | -18.5% | 4.1881% | -16.2% |  |
| 2015-12-15 | EGRX@2014-02-12 | EGRX | 0.44565 | 9.0% | 4.0098% | -15.5% |  |
| 2020-02-27 | ESPR@2013-06-26 | ESPR | -0.47289 | -8.3% | 3.9373% | -15.3% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.23983 | 16.2% | -3.8920% | 15.1% |  |
| 2018-10-03 | INSM@2004-01-02 | INSM | -0.39129 | 9.9% | -3.8884% | 15.1% |  |
| 2021-01-27 | AUPH@2014-09-02 | AUPH | 0.43263 | -8.9% | -3.8548% | 14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.42 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **75,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
