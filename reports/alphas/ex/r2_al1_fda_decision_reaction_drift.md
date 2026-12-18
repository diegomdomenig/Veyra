# r2_al1_fda_decision_reaction_drift

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; x = clip(RZ, +-4) where |RZ| >= 1, decayed linearly over 20 sessions (catalogue main, variant a).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.19** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.17 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.16 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 30% / 283% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.13 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.12 | -0.05 |
| residual Sharpe after momentum and reversal | 0.17 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.11 |
| rank IC x 100 | -0.21 | -1.01 |
| IC t-stat | -0.41 | -1.71 |
| P&L t-stat, gross, unsmoothed | -0.38 | -0.16 |
| Sharpe, gross, best-net half-life | 0.19 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.19 | **0.17** | 0.08 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.12 | -0.15 | 0.06 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.08 | 0.04 | 0.01 | -0.05 | 0.05 | 0.01 | -0.00 | 0.04 | -0.00 | -0.01 | 0.04 | 0.02 | 0.00 | 0.02 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | -0.12 | -2.01% | 1.25% | 9.9% |
| 2 | -0.46 | -0.27 | -2.78% | 1.00% | 8.0% |
| 5 | -0.52 | -0.36 | -3.28% | 0.84% | 6.7% |
| 10 | -0.35 | -0.21 | -2.19% | 0.69% | 5.5% |
| 20 | -0.04 | 0.08 | -0.29% | 0.61% | 4.9% |
| 40 | 0.07 | 0.19 | 0.49% | 0.54% | 4.3% |
| 60 | -0.01 | 0.10 | -0.08% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | 0.08 | -0.02 | -0.48 | -0.26 | 0.08 | 0.12 | 0.05 | -0.17 | -0.14 | 0.11 | 0.16 | 0.48 | 0.55 | 1.21 | 0.93 | 0.76 | 1.24 | 1.16 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.93 | 1.12 | 1.01 | 1.34 | 1.16 | 1.12 | 1.01 |
| 2013 | -1.37 | -0.88 | -1.01 | 0.11 | -0.14 | -0.88 | -1.01 |
| 2014 | -3.84 | -0.89 | -1.01 | -0.40 | -0.66 | -0.89 | -1.01 |
| 2015 | 0.40 | 0.66 | 0.54 | 0.32 | -0.02 | 0.66 | 0.54 |
| 2016 | 3.52 | 1.51 | 1.40 | 2.32 | 2.13 | 1.51 | 1.40 |
| 2017 | -0.76 | -0.73 | -0.86 | 0.41 | 0.17 | -0.73 | -0.86 |
| 2018 | 1.13 | -1.19 | -1.33 | -0.92 | -1.23 | -1.19 | -1.33 |
| 2019 | -0.59 | -0.31 | -0.43 | 1.57 | 1.21 | -0.31 | -0.43 |
| 2020 | -1.19 | 1.15 | 1.04 | -0.94 | -1.16 | 1.15 | 1.04 |
| 2021 | -0.37 | 0.44 | 0.32 | -1.68 | -1.97 | 0.44 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.19

- Top 1% of name-days: 40% of the gross P&L (30% of the absolute contributions); top 10 names: 283%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 1.01% against 1.26%).
- Against the market: long side 0.74% a year (Sharpe 0.09), short side 0.52% (Sharpe 0.07; positive = its names lagged the market); long share 59%. Raw: long 7.54%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.58% | 0.17 | 0.14 |
| mid | 11% | 0.14% | 0.03 | 0.17 |
| high | 44% | 0.55% | 0.11 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.773% | 61.2% | 1923 |
| REGN@2004-01-02 | REGN | 0.631% | 50.0% | 2255 |
| BMRN@2004-01-02 | BMRN | -0.627% | -49.7% | 2255 |
| KERX@2004-01-02 | KERX | 0.612% | 48.5% | 789 |
| VRTX@2004-01-02 | VRTX | 0.603% | 47.8% | 2255 |
| EXEL@2004-01-02 | EXEL | 0.571% | 45.3% | 1604 |
| SGEN@2004-01-02 | SGEN | 0.507% | 40.1% | 2255 |
| LLY@2004-01-02 | LLY | 0.471% | 37.3% | 2255 |
| VNDA@2006-04-12 | VNDA | 0.424% | 33.6% | 1923 |
| PGNX@2004-01-02 | PGNX | -0.388% | -30.7% | 664 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07761 | 55.4% | 4.2967% | 34.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.08246 | -44.4% | -3.6638% | -29.1% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.17006 | -17.2% | 2.9305% | 23.2% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.18349 | -12.0% | -2.1933% | -17.4% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.18293 | 11.4% | 2.0862% | 16.5% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.12553 | -16.3% | 2.0402% | 16.2% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.04327 | -44.3% | 1.9169% | 15.2% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10213 | 17.9% | 1.8273% | 14.5% |  |
| 2017-03-15 | AMPH@2014-06-25 | AMPH | -0.17367 | 10.1% | -1.7509% | -13.9% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.10512 | 15.7% | 1.6483% | 13.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: -173% of the gross P&L (40% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.61% against -0.66%).
- Against the market: long side -0.06% a year (Sharpe -0.01), short side -0.60% (Sharpe -0.10; positive = its names lagged the market); long share 9%. Raw: long 2.64%, short -3.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | -0.15% | -0.05 | 0.07 |
| mid | 67% | -0.45% | -0.12 | 0.07 |
| high | 11% | -0.07% | -0.02 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SUPN@2012-05-01 | SUPN | 0.651% | -97.9% | 855 |
| OMER@2009-10-08 | OMER | -0.556% | 83.6% | 874 |
| BIIB@2004-01-02 | BIIB | -0.498% | 74.9% | 997 |
| VRX@2004-01-02 | BHC | -0.476% | 71.7% | 997 |
| RDUS@2014-06-06 | RDUS | -0.457% | 68.7% | 855 |
| VRTX@2004-01-02 | VRTX | 0.407% | -61.2% | 997 |
| AMGN@2004-01-02 | AMGN | -0.349% | 52.5% | 997 |
| ESPR@2013-06-26 | ESPR | 0.303% | -45.6% | 874 |
| PTLA@2013-05-22 |  | 0.302% | -45.4% | 665 |
| INSM@2004-01-02 | INSM | 0.278% | -41.9% | 945 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.14145 | -23.4% | 3.3048% | -49.8% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22167 | -13.0% | 2.8867% | -43.5% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.15089 | 17.1% | -2.5817% | 38.9% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17877 | 14.3% | 2.5583% | -38.5% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16586 | -14.6% | -2.4211% | 36.5% |  |
| 2021-11-01 | OMER@2009-10-08 | OMER | -0.22699 | 9.7% | -2.2083% | 33.3% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19812 | 10.6% | 2.1089% | -31.8% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.12160 | -17.2% | 2.0954% | -31.6% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.21982 | 9.1% | -2.0073% | 30.2% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20094 | -9.9% | 1.9819% | -29.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | -0.75 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **17,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
