# r2_al1_fda_decision_reaction_drift__ap_cont_d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) without threshold, decayed over 40 (breadth).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.07 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.04 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1172% / 24% / 2663% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0043 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.35 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / -0.91% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.02 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.45 | -0.39 |
| residual Sharpe after momentum and reversal | -0.07 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.17 |
| rank IC x 100 | 0.46 | -0.68 |
| IC t-stat | 1.81 | -1.77 |
| P&L t-stat, gross, unsmoothed | -1.35 | -1.23 |
| Sharpe, gross, best-net half-life | 0.01 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.11 |
| best-net half-life | 40 | 60 |
| style R² | 0.01 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.01 | **-0.07** | 0.07 | 0.12 | 0.01 |
| unsmoothed (h0) | -0.45 | -0.52 | 0.05 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.00 | 0.03 | -0.01 | 0.01 | 0.05 | -0.07 | 0.02 | 0.01 | -0.06 | -0.00 | 0.01 | 0.00 | 0.04 | 0.01 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.45 | -4.41% | 1.55% | 12.3% |
| 2 | -0.51 | -0.28 | -2.95% | 1.11% | 8.8% |
| 5 | -0.35 | -0.14 | -1.99% | 0.91% | 7.2% |
| 10 | -0.27 | -0.09 | -1.53% | 0.78% | 6.2% |
| 20 | -0.19 | -0.03 | -1.11% | 0.66% | 5.3% |
| 40 | -0.14 | 0.01 | -0.77% | 0.58% | 4.6% |
| 60 | -0.16 | -0.02 | -0.92% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.44 | 0.32 | 0.40 | 0.50 | 0.55 | 0.60 | 0.57 | 0.57 | 0.56 | 0.59 | 0.45 | 0.43 | 0.42 | 0.50 | 0.53 | 0.48 | 0.59 | 0.67 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 0.60 | 0.47 | -0.11 | -0.46 | 0.60 | 0.47 |
| 2013 | 0.60 | 0.90 | 0.71 | 0.25 | -0.14 | 0.90 | 0.71 |
| 2014 | 0.23 | -0.12 | -0.25 | -0.43 | -0.72 | -0.12 | -0.25 |
| 2015 | 0.43 | -0.27 | -0.43 | 0.16 | -0.15 | -0.27 | -0.43 |
| 2016 | 1.27 | 0.02 | -0.12 | -0.50 | -0.77 | 0.02 | -0.12 |
| 2017 | 0.88 | -0.52 | -0.70 | -1.30 | -1.60 | -0.52 | -0.70 |
| 2018 | -0.24 | -2.09 | -2.25 | -1.33 | -1.64 | -2.09 | -2.25 |
| 2019 | 0.43 | -0.17 | -0.31 | 0.80 | 0.49 | -0.17 | -0.31 |
| 2020 | 0.43 | 1.31 | 1.18 | -0.94 | -1.22 | 1.31 | 1.18 |
| 2021 | 0.02 | 0.01 | -0.13 | -1.01 | -1.32 | 0.01 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.01

- Top 1% of name-days: 1172% of the gross P&L (24% of the absolute contributions); top 10 names: 2663%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.21% against 0.06%).
- Against the market: long side 0.93% a year (Sharpe 0.12), short side -0.91% (Sharpe -0.12; positive = its names lagged the market); long share 3706%. Raw: long 8.81%, short -8.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1154% | -0.67% | -0.24 | 0.14 |
| mid | -1310% | -0.76% | -0.22 | 0.20 |
| high | 2564% | 1.48% | 0.34 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HZNP@2011-07-28 | HZNP | 1.090% | 1884.5% | 2016 |
| ANAC@2010-11-24 |  | -0.556% | -961.8% | 501 |
| LLY@2004-01-02 | LLY | 0.503% | 869.5% | 2517 |
| EXEL@2004-01-02 | EXEL | 0.444% | 768.2% | 1659 |
| VRTX@2004-01-02 | VRTX | 0.433% | 749.5% | 2517 |
| EGRX@2014-02-12 | EGRX | -0.427% | -738.8% | 1680 |
| ARRY@2004-01-02 |  | 0.426% | 736.0% | 1023 |
| ABBVw@2012-12-10 | ABBV | 0.415% | 717.2% | 2035 |
| AMGN@2004-01-02 | AMGN | -0.411% | -710.0% | 2517 |
| HSP@2004-05-03 |  | -0.377% | -651.3% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.05613 | 55.4% | 3.1073% | 537.9% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.04851 | 56.9% | 2.7626% | 478.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00991 | 199.7% | -1.9790% | -342.6% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.03927 | -44.3% | 1.7394% | 301.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.03806 | -44.4% | -1.6910% | -292.7% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | -0.03612 | -44.2% | 1.5979% | 276.6% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.04479 | -34.0% | 1.5220% | 263.4% |  |
| 2020-03-17 | BPMC@2015-04-30 | BPMC | 0.07457 | 20.1% | 1.4973% | 259.2% |  |
| 2019-02-28 | HZNP@2011-07-28 | HZNP | 0.04461 | 32.8% | 1.4620% | 253.1% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | -0.03907 | 35.2% | -1.3772% | -238.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.45

- Top 1% of name-days: 68% of the gross P&L (29% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -2.55% against -2.62%).
- Against the market: long side -0.57% a year (Sharpe -0.08), short side -2.12% (Sharpe -0.28; positive = its names lagged the market); long share 21%. Raw: long 7.23%, short -9.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.35% | -0.12 | 0.12 |
| mid | 62% | -1.61% | -0.51 | 0.15 |
| high | 25% | -0.66% | -0.14 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -1.011% | 38.6% | 2506 |
| AMGN@2004-01-02 | AMGN | -0.854% | 32.6% | 2506 |
| PFE@2004-01-02 | PFE | 0.848% | -32.4% | 2506 |
| ARRY@2004-01-02 |  | 0.653% | -24.9% | 1023 |
| JNJ@2004-01-02 | JNJ | -0.582% | 22.2% | 2506 |
| HSP@2004-05-03 |  | -0.397% | 15.2% | 932 |
| MYL@2004-01-02 |  | -0.396% | 15.1% | 2233 |
| ALXN@2004-01-02 |  | -0.393% | 15.0% | 2400 |
| HRTX@2014-01-23 | HRTX | -0.392% | 15.0% | 1616 |
| JAZZ@2007-06-01 | JAZZ | 0.390% | -14.9% | 2506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.05205 | 56.9% | 2.9639% | -11.3% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.10510 | 25.4% | -2.6730% | 10.2% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.06902 | -34.0% | 2.3454% | -9.0% |  |
| 2017-05-08 | HZNP@2011-07-28 | HZNP | 0.05433 | -35.0% | -1.9042% | 7.3% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.07012 | -23.4% | 1.6382% | -6.3% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | -0.06744 | -21.9% | 1.4800% | -5.7% |  |
| 2013-05-10 | WPI@2004-01-02 | ACT | 0.11978 | 12.2% | 1.4635% | -5.6% |  |
| 2014-05-27 | DYAX@2004-01-02 | DYAX | 0.05311 | 27.4% | 1.4564% | -5.6% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.05508 | 25.4% | 1.3970% | -5.3% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.09581 | -14.3% | 1.3738% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.26 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **75,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
