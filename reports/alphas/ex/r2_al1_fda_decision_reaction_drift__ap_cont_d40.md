# r2_al1_fda_decision_reaction_drift__ap_cont_d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) without threshold, decayed over 40 (breadth).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.07 / -0.47 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.04 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 242% / 25% / 1489% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.95% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.03 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.40 | -0.35 |
| residual Sharpe after momentum and reversal | -0.07 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.18 |
| rank IC x 100 | 0.52 | -0.63 |
| IC t-stat | 2.06 | -1.65 |
| P&L t-stat, gross, unsmoothed | -1.19 | -1.12 |
| Sharpe, gross, best-net half-life | 0.01 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.12 |
| best-net half-life | 40 | 60 |
| style R² | 0.01 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.01 | **-0.07** | 0.07 | 0.12 | 0.01 |
| unsmoothed (h0) | -0.40 | -0.47 | 0.05 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | -0.01 | 0.03 | -0.00 | 0.02 | 0.05 | -0.07 | 0.01 | 0.00 | -0.05 | 0.00 | 0.01 | 0.00 | 0.04 | 0.01 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.40 | -4.12% | 1.55% | 12.3% |
| 2 | -0.47 | -0.23 | -2.68% | 1.12% | 8.9% |
| 5 | -0.31 | -0.10 | -1.76% | 0.92% | 7.3% |
| 10 | -0.24 | -0.06 | -1.36% | 0.78% | 6.2% |
| 20 | -0.18 | -0.02 | -1.01% | 0.66% | 5.3% |
| 40 | -0.13 | 0.01 | -0.75% | 0.58% | 4.6% |
| 60 | -0.16 | -0.02 | -0.92% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.53 | 0.38 | 0.46 | 0.56 | 0.60 | 0.65 | 0.63 | 0.65 | 0.65 | 0.67 | 0.51 | 0.51 | 0.49 | 0.60 | 0.61 | 0.57 | 0.69 | 0.75 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 0.60 | 0.47 | -0.11 | -0.46 | 0.60 | 0.47 |
| 2013 | 0.63 | 0.90 | 0.71 | 0.25 | -0.14 | 0.90 | 0.71 |
| 2014 | 0.39 | 0.16 | 0.02 | -0.16 | -0.44 | 0.16 | 0.02 |
| 2015 | 0.56 | 0.02 | -0.14 | 0.22 | -0.09 | 0.02 | -0.14 |
| 2016 | 1.31 | -0.14 | -0.28 | -0.63 | -0.90 | -0.14 | -0.28 |
| 2017 | 1.20 | -0.50 | -0.67 | -1.30 | -1.62 | -0.50 | -0.67 |
| 2018 | -0.15 | -1.98 | -2.14 | -1.22 | -1.53 | -1.98 | -2.14 |
| 2019 | 0.32 | -0.45 | -0.58 | 0.73 | 0.43 | -0.45 | -0.58 |
| 2020 | 0.43 | 1.12 | 0.98 | -0.94 | -1.22 | 1.12 | 0.98 |
| 2021 | -0.00 | 0.07 | -0.06 | -0.77 | -1.08 | 0.07 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.01

- Top 1% of name-days: 242% of the gross P&L (25% of the absolute contributions); top 10 names: 1489%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.24% against 0.08%).
- Against the market: long side 1.00% a year (Sharpe 0.13), short side -0.95% (Sharpe -0.13; positive = its names lagged the market); long share 1973%. Raw: long 8.88%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -393% | -0.32% | -0.11 | 0.14 |
| mid | -1552% | -1.27% | -0.37 | 0.19 |
| high | 2045% | 1.67% | 0.38 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HZNP@2011-07-28 | HZNP | 0.751% | 920.2% | 2016 |
| ANAC@2010-11-24 |  | -0.573% | -702.3% | 501 |
| LLY@2004-01-02 | LLY | 0.533% | 652.9% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.461% | 564.5% | 2517 |
| EGRX@2014-02-12 | EGRX | -0.457% | -560.2% | 1680 |
| EXEL@2004-01-02 | EXEL | 0.445% | 544.9% | 1659 |
| ABBVw@2012-12-10 | ABBV | 0.437% | 535.1% | 2035 |
| AMGN@2004-01-02 | AMGN | -0.429% | -525.4% | 2517 |
| ARRY@2004-01-02 |  | 0.428% | 524.7% | 1023 |
| HSP@2004-05-03 |  | -0.379% | -464.9% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.05613 | 55.4% | 3.1072% | 381.3% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.04894 | 56.9% | 2.7868% | 342.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00991 | 199.7% | -1.9792% | -242.9% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.03963 | -44.3% | 1.7555% | 215.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.03933 | -44.4% | -1.7472% | -214.4% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | -0.03629 | -44.2% | 1.6054% | 197.0% |  |
| 2020-03-17 | BPMC@2015-04-30 | BPMC | 0.07737 | 20.1% | 1.5535% | 190.6% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.04566 | -34.0% | 1.5516% | 190.4% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | -0.03938 | 35.2% | -1.3882% | -170.3% |  |
| 2017-07-19 | VRTX@2004-01-02 | VRTX | 0.06404 | 20.8% | 1.3341% | 163.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 92% of the gross P&L (29% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -2.33% against -2.32%).
- Against the market: long side -0.16% a year (Sharpe -0.02), short side -2.23% (Sharpe -0.30; positive = its names lagged the market); long share 7%. Raw: long 7.64%, short -9.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.27% | -0.09 | 0.12 |
| mid | 63% | -1.46% | -0.48 | 0.15 |
| high | 26% | -0.60% | -0.12 | 0.73 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -1.023% | 44.1% | 2506 |
| AMGN@2004-01-02 | AMGN | -0.881% | 38.0% | 2506 |
| PFE@2004-01-02 | PFE | 0.860% | -37.1% | 2506 |
| ARRY@2004-01-02 |  | 0.683% | -29.4% | 1023 |
| JNJ@2004-01-02 | JNJ | -0.588% | 25.3% | 2506 |
| JAZZ@2007-06-01 | JAZZ | 0.478% | -20.6% | 2506 |
| ALXN@2004-01-02 |  | -0.424% | 18.3% | 2400 |
| MYL@2004-01-02 |  | -0.417% | 18.0% | 2233 |
| HRTX@2014-01-23 | HRTX | -0.397% | 17.1% | 1616 |
| HSP@2004-05-03 |  | -0.396% | 17.1% | 932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.05387 | 56.9% | 3.0675% | -13.2% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.10510 | 25.4% | -2.6730% | 11.5% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.06902 | -34.0% | 2.3454% | -10.1% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.07065 | -23.4% | 1.6507% | -7.1% |  |
| 2014-05-27 | DYAX@2004-01-02 | DYAX | 0.05909 | 27.4% | 1.6206% | -7.0% |  |
| 2015-04-08 | MYL@2004-01-02 | MYL | -0.10832 | 14.8% | -1.5984% | 6.9% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | -0.06744 | -21.9% | 1.4800% | -6.4% |  |
| 2013-05-10 | WPI@2004-01-02 | ACT | 0.11978 | 12.2% | 1.4635% | -6.3% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.05740 | 25.4% | 1.4558% | -6.3% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.09581 | -14.3% | 1.3738% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.25 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **17,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
