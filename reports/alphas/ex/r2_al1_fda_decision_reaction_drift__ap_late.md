# r2_al1_fda_decision_reaction_drift__ap_late

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the catalogue's x decayed over 20 from 21 sessions after the reaction (rows k+21 .. k+40: does the drift come late, or reverse?).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.42** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.41 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.42 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 29% / 145% |
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 2.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 2.17% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 1.84% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.35 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.08 | -0.31 |
| residual Sharpe after momentum and reversal | 0.41 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.35 |
| rank IC x 100 | 1.09 | 0.62 |
| IC t-stat | 2.18 | 0.94 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.96 |
| Sharpe, gross, best-net half-life | 0.42 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.29 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.42 | **0.41** | 0.04 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.08 | -0.16 | 0.01 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.07 | 0.06 | -0.02 | -0.04 | 0.02 | -0.00 | 0.02 | 0.05 | -0.01 | -0.01 | 0.05 | 0.02 | -0.02 | 0.01 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.08 | -1.67% | 1.14% | 9.0% |
| 2 | -0.16 | 0.02 | -0.91% | 0.94% | 7.5% |
| 5 | -0.14 | 0.02 | -0.84% | 0.81% | 6.4% |
| 10 | 0.12 | 0.26 | 0.77% | 0.71% | 5.6% |
| 20 | 0.30 | 0.42 | 2.09% | 0.60% | 4.8% |
| 40 | 0.32 | 0.42 | 2.17% | 0.50% | 4.0% |
| 60 | 0.23 | 0.33 | 1.56% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 0.56 | 0.58 | 0.62 | 0.76 | 0.58 | 0.44 | 0.06 | 0.14 | -0.14 | 0.18 | 0.62 | 0.36 | 0.10 | 0.66 | 0.10 | 0.52 | 0.29 | 0.23 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 6.41 | 0.52 | 0.41 | 1.23 | 1.07 | 0.52 | 0.41 |
| 2013 | -0.53 | -0.69 | -0.84 | -0.86 | -1.19 | -0.69 | -0.84 |
| 2014 | 2.81 | -0.50 | -0.62 | -0.09 | -0.41 | -0.50 | -0.62 |
| 2015 | 2.44 | 0.54 | 0.44 | 0.26 | -0.10 | 0.54 | 0.44 |
| 2016 | 0.76 | 1.12 | 1.02 | -1.57 | -1.85 | 1.12 | 1.02 |
| 2017 | 3.64 | 0.22 | 0.08 | -1.34 | -1.57 | 0.22 | 0.08 |
| 2018 | -1.90 | -1.25 | -1.38 | -1.70 | -1.95 | -1.25 | -1.38 |
| 2019 | -0.25 | 0.51 | 0.44 | 0.71 | 0.32 | 0.51 | 0.44 |
| 2020 | 1.18 | 1.40 | 1.29 | 0.74 | 0.55 | 1.40 | 1.29 |
| 2021 | 1.85 | 1.09 | 0.98 | 0.86 | 0.57 | 1.09 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.42

- Top 1% of name-days: 92% of the gross P&L (29% of the absolute contributions); top 10 names: 145%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.79% against 2.89%).
- Against the market: long side 1.04% a year (Sharpe 0.12), short side 1.84% (Sharpe 0.25; positive = its names lagged the market); long share 36%. Raw: long 7.49%, short -4.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.32% | 0.10 | 0.14 |
| mid | 43% | 1.23% | 0.25 | 0.18 |
| high | 46% | 1.34% | 0.28 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.887% | 30.6% | 2259 |
| KERX@2004-01-02 | KERX | 0.807% | 27.9% | 782 |
| EXEL@2004-01-02 | EXEL | 0.799% | 27.6% | 1570 |
| KPTI@2013-11-06 | KPTI | 0.769% | 26.6% | 1699 |
| BMRN@2004-01-02 | BMRN | -0.764% | -26.4% | 2259 |
| EOLS@2018-02-08 | EOLS | -0.715% | -24.7% | 271 |
| LLY@2004-01-02 | LLY | 0.707% | 24.4% | 2259 |
| ABBVw@2012-12-10 | ABBV | 0.602% | 20.8% | 1916 |
| RDUS@2014-06-06 | RDUS | 0.576% | 19.9% | 1660 |
| SGEN@2004-01-02 | SGEN | 0.537% | 18.5% | 2259 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07775 | 55.4% | 4.3044% | 14.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.08599 | -44.4% | -3.8206% | -13.2% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.19664 | -17.4% | -3.4259% | -11.9% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.18578 | 16.2% | 3.0104% | 10.4% |  |
| 2019-06-07 | EOLS@2018-02-08 | EOLS | 0.18126 | -13.8% | -2.5016% | -8.7% |  |
| 2019-05-17 | EOLS@2018-02-08 | EOLS | 0.19605 | -12.5% | -2.4413% | -8.4% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.19841 | -12.0% | -2.3716% | -8.2% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.05134 | -44.3% | 2.2741% | 7.9% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.19927 | 11.4% | 2.2726% | 7.9% |  |
| 2016-06-10 | EGRX@2014-02-12 | EGRX | 0.07823 | 27.8% | 2.1750% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 218% of the gross P&L (40% of the absolute contributions); top 10 names: -229%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.32% against -0.44%).
- Against the market: long side 1.23% a year (Sharpe 0.23), short side -1.69% (Sharpe -0.30; positive = its names lagged the market); long share -268%. Raw: long 3.65%, short -4.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | 0.14% | 0.05 | 0.05 |
| mid | 245% | -1.08% | -0.30 | 0.06 |
| high | -114% | 0.50% | 0.13 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGEN@2004-01-02 | SGEN | 0.617% | -139.7% | 882 |
| PFE@2004-01-02 | PFE | 0.564% | -127.7% | 882 |
| LLY@2004-01-02 | LLY | 0.505% | -114.3% | 882 |
| PCRX@2011-02-03 | PCRX | -0.498% | 112.6% | 849 |
| RDUS@2014-06-06 | RDUS | -0.492% | 111.5% | 739 |
| EPZM@2013-05-31 | EPZM | 0.348% | -78.8% | 767 |
| AMGN@2004-01-02 | AMGN | -0.342% | 77.4% | 882 |
| MRK@2004-01-02 | MRK | 0.339% | -76.7% | 882 |
| SUPN@2012-05-01 | SUPN | -0.328% | 74.3% | 729 |
| ABBVw@2012-12-10 | ABBV | 0.297% | -67.1% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.24588 | 20.6% | -5.0569% | 114.6% |  |
| 2020-03-13 | BIIB@2004-01-02 | BIIB | 0.23846 | 13.5% | 3.2220% | -73.0% |  |
| 2020-03-12 | EPZM@2013-05-31 | EPZM | -0.23176 | -13.3% | 3.0759% | -69.7% |  |
| 2020-03-18 | EPZM@2013-05-31 | EPZM | -0.24518 | -12.2% | 3.0031% | -68.1% |  |
| 2020-03-16 | EPZM@2013-05-31 | EPZM | -0.23616 | -11.8% | 2.7940% | -63.3% |  |
| 2018-09-13 | PGNX@2004-01-02 | PGNX | 0.14269 | -17.9% | -2.5508% | 57.8% |  |
| 2017-11-08 | PCRX@2011-02-03 | PCRX | -0.14384 | 17.0% | -2.4418% | 55.3% |  |
| 2018-07-06 | BIIB@2004-01-02 | BIIB | -0.12192 | 19.6% | -2.3938% | 54.3% |  |
| 2020-03-11 | EPZM@2013-05-31 | EPZM | -0.22357 | -10.1% | 2.2542% | -51.1% |  |
| 2018-02-12 | LJPC@2004-01-02 | LJPC | 0.16119 | -13.1% | -2.1096% | 47.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.95 | 0.88 |

## Trials

Trials in this window, every evaluation counted: **17,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
