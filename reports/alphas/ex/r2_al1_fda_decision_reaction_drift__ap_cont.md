# r2_al1_fda_decision_reaction_drift__ap_cont

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) without the |RZ| >= 1 threshold, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.00 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.02 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 312% / 25% / 390% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0095 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / -0.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.13 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.04 | 0.04 |
| residual Sharpe after momentum and reversal | 0.00 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.03 |
| rank IC x 100 | 0.18 | -0.27 |
| IC t-stat | 0.66 | -0.68 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.14 |
| Sharpe, gross, best-net half-life | 0.10 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.10 | **0.00** | 0.10 | 0.12 | 0.01 |
| unsmoothed (h0) | -0.04 | -0.07 | 0.04 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.01 | 0.02 | -0.00 | 0.01 | 0.07 | -0.07 | 0.02 | 0.00 | -0.04 | 0.00 | -0.00 | 0.00 | 0.05 | 0.01 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.04 | -2.84% | 2.36% | 18.7% |
| 2 | -0.35 | -0.06 | -2.28% | 1.65% | 13.1% |
| 5 | -0.40 | -0.16 | -2.54% | 1.30% | 10.3% |
| 10 | -0.35 | -0.14 | -2.12% | 1.05% | 8.3% |
| 20 | -0.11 | 0.06 | -0.69% | 0.81% | 6.4% |
| 40 | -0.06 | 0.10 | -0.36% | 0.65% | 5.2% |
| 60 | -0.10 | 0.05 | -0.57% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.23 | 0.16 | 0.24 | 0.13 | 0.17 | 0.15 | 0.47 | 0.50 | 0.62 | 0.69 | 0.67 | 0.61 | 0.61 | 0.63 | 0.54 | 0.51 | 0.63 | 0.67 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.98 | 0.67 | 0.54 | -0.05 | -0.40 | 0.67 | 0.54 |
| 2013 | 0.32 | 1.32 | 1.11 | 0.19 | -0.25 | 1.32 | 1.11 |
| 2014 | 0.64 | 0.20 | 0.05 | -1.37 | -1.78 | 0.20 | 0.05 |
| 2015 | 0.11 | 0.66 | 0.47 | -0.03 | -0.51 | 0.66 | 0.47 |
| 2016 | 1.43 | -0.16 | -0.31 | 0.38 | 0.03 | -0.16 | -0.31 |
| 2017 | 0.81 | -0.98 | -1.18 | 0.07 | -0.39 | -0.98 | -1.18 |
| 2018 | 0.18 | -1.96 | -2.12 | -0.66 | -1.08 | -1.96 | -2.12 |
| 2019 | -0.56 | -0.17 | -0.34 | 1.71 | 1.34 | -0.17 | -0.34 |
| 2020 | 0.09 | 0.98 | 0.84 | -0.08 | -0.48 | 0.98 | 0.84 |
| 2021 | -0.60 | -0.03 | -0.17 | -1.01 | -1.43 | -0.03 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.10

- Top 1% of name-days: 312% of the gross P&L (25% of the absolute contributions); top 10 names: 390%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.13% against 0.54%).
- Against the market: long side 1.10% a year (Sharpe 0.15), short side -0.59% (Sharpe -0.08; positive = its names lagged the market); long share 214%. Raw: long 8.97%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -110% | -0.59% | -0.21 | 0.14 |
| mid | -265% | -1.43% | -0.44 | 0.18 |
| high | 474% | 2.57% | 0.57 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HZNP@2011-07-28 | HZNP | 0.779% | 143.7% | 2015 |
| JNJ@2004-01-02 | JNJ | -0.579% | -106.7% | 2517 |
| ANAC@2010-11-24 |  | -0.572% | -105.5% | 501 |
| ABBVw@2012-12-10 | ABBV | 0.570% | 105.1% | 2035 |
| LLY@2004-01-02 | LLY | 0.539% | 99.5% | 2517 |
| ARRY@2004-01-02 |  | 0.500% | 92.3% | 1015 |
| VRTX@2004-01-02 | VRTX | 0.469% | 86.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.436% | -80.4% | 2328 |
| EXEL@2004-01-02 | EXEL | 0.422% | 77.8% | 1648 |
| JAZZ@2007-06-01 | JAZZ | 0.420% | 77.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06322 | 55.4% | 3.4998% | 64.6% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.05873 | 56.9% | 3.3443% | 61.7% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.07268 | -34.0% | 2.4697% | 45.6% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.07205 | 25.4% | -1.8325% | -33.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00888 | 199.7% | -1.7726% | -32.7% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.12694 | -12.4% | -1.5792% | -29.2% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.13494 | -11.1% | 1.5031% | 27.7% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.13206 | -11.0% | 1.4560% | 26.9% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.02886 | -44.3% | 1.2784% | 23.6% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.05359 | -23.4% | 1.2521% | 23.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 423% of the gross P&L (33% of the absolute contributions); top 10 names: 172%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.37% against -0.25%).
- Against the market: long side -0.45% a year (Sharpe -0.06), short side 0.18% (Sharpe 0.02; positive = its names lagged the market); long share 165%. Raw: long 7.25%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | -0.06% | -0.02 | 0.12 |
| mid | 152% | -0.38% | -0.11 | 0.14 |
| high | -76% | 0.19% | 0.03 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.924% | -374.4% | 975 |
| VRX@2004-01-02 | BHC | -0.906% | 367.1% | 2344 |
| AMGN@2004-01-02 | AMGN | -0.724% | 293.3% | 2344 |
| JNJ@2004-01-02 | JNJ | -0.688% | 278.6% | 2344 |
| MRK@2004-01-02 | MRK | 0.609% | -246.8% | 2344 |
| JAZZ@2007-06-01 | JAZZ | 0.457% | -185.0% | 2344 |
| MYL@2004-01-02 |  | -0.450% | 182.2% | 2074 |
| GILD@2004-01-02 | GILD | -0.394% | 159.6% | 2344 |
| WPI@2004-01-02 |  | 0.388% | -157.1% | 1948 |
| PFE@2004-01-02 | PFE | 0.360% | -145.7% | 2344 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.07997 | 56.9% | 4.5536% | -184.7% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.15072 | 25.4% | -3.8335% | 155.5% |  |
| 2020-10-15 | VRTX@2004-01-02 | VRTX | 0.09162 | -20.7% | -1.8962% | 76.9% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.08953 | -20.3% | 1.8158% | -73.7% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | -0.08180 | -21.9% | 1.7953% | -72.8% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.09512 | -18.5% | 1.7615% | -71.4% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.12078 | 14.3% | 1.7285% | -70.1% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.11708 | -14.3% | 1.6787% | -68.1% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.07175 | -23.4% | 1.6764% | -68.0% |  |
| 2013-05-10 | WPI@2004-01-02 | ACT | 0.13655 | 12.2% | 1.6684% | -67.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | -0.20 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **17,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
