# r2_fq66_value_remeasured_composite__ctrl_tiy

Control (FQ66 component, FQ69): within-industry rank of taxable income (current tax, else cash taxes, over the statutory rate) / market cap, clipped to [-0.2, 0.5], missing in the TCJA window; ex-financials.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.02 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.18 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 16% / 55% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.76 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -1.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.14 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.23 | -0.16 |
| residual Sharpe after momentum and reversal | 0.02 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.10 |
| rank IC x 100 | -0.08 | 0.09 |
| IC t-stat | -0.49 | 0.50 |
| P&L t-stat, gross, unsmoothed | -0.76 | -0.53 |
| Sharpe, gross, best-net half-life | -0.22 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.31 |
| best-net half-life | 20 | 2 |
| style R² | 0.63 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.21 | **0.02** | -0.45 | 0.01 | 0.38 |
| unsmoothed (h0) | -0.23 | -0.05 | -0.45 | 0.04 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.13 | -0.35 | -0.03 | 0.04 | -0.14 | -0.59 | 0.04 | -0.43 | -0.02 | 0.42 | 0.41 | 0.47 | 0.37 | -0.39 | 0.63 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.23 | -1.66% | 0.65% | 5.1% |
| 2 | -0.42 | -0.21 | -1.40% | 0.46% | 3.6% |
| 5 | -0.54 | -0.34 | -1.76% | 0.42% | 3.3% |
| 10 | -0.52 | -0.32 | -1.68% | 0.40% | 3.2% |
| 20 | -0.41 | -0.22 | -1.34% | 0.39% | 3.1% |
| 40 | -0.47 | -0.28 | -1.50% | 0.35% | 2.8% |
| 60 | -0.49 | -0.31 | -1.55% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.06 | -0.06 | -0.04 | -0.06 | -0.06 | -0.06 | -0.08 | -0.10 | -0.12 | -0.13 | -0.12 | -0.11 | -0.13 | -0.12 | -0.12 | -0.13 | -0.13 | -0.15 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -0.43 | -0.80 | -0.34 | -0.82 | -0.47 | -0.80 |
| 2013 | 0.54 | 0.56 | 0.16 | 0.64 | 0.11 | 0.45 | 0.10 |
| 2014 | 0.13 | -0.23 | -0.55 | -0.26 | -0.68 | -0.41 | -0.68 |
| 2015 | -0.15 | -0.22 | -0.45 | -0.16 | -0.46 | -0.24 | -0.44 |
| 2016 | 0.84 | 1.87 | 1.65 | 1.89 | 1.60 | 1.68 | 1.50 |
| 2017 | -0.13 | -0.75 | -0.99 | -0.70 | -1.01 | -0.99 | -1.19 |
| 2018 | -0.82 | -0.97 | -1.25 | -1.39 | -1.70 | -1.17 | -1.44 |
| 2019 | -0.89 | -0.82 | -1.09 | -0.81 | -1.14 | -0.09 | -0.40 |
| 2020 | -1.36 | -1.11 | -1.24 | -0.96 | -1.12 | -1.33 | -1.44 |
| 2021 | 0.54 | 1.17 | 1.00 | 1.09 | 0.87 | 1.11 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.21

- Top 1% of name-days: 9% of the gross P&L (16% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.60% against -0.69%).
- Against the market: long side 0.13% a year (Sharpe 0.06), short side -0.83% (Sharpe -0.46; positive = its names lagged the market); long share -19%. Raw: long 7.59%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -51% | 0.35% | 0.26 | 0.32 |
| mid | 48% | -0.33% | -0.22 | 0.32 |
| high | 103% | -0.71% | -0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | -0.133% | 19.2% | 2263 |
| GFF@2004-01-02 | GFF | 0.120% | -17.4% | 2267 |
| GEF@2004-01-02 | GEF | 0.105% | -15.2% | 2257 |
| ACET@2004-01-02 | ACET | -0.102% | 14.7% | 585 |
| SNX@2004-01-02 | SNX | -0.099% | 14.4% | 2200 |
| HPEw@2015-10-19 | HPE | -0.098% | 14.2% | 1064 |
| HOLX@2004-01-02 | HOLX | 0.096% | -13.9% | 2265 |
| COHR@2004-01-02 | COHR | -0.093% | 13.4% | 2270 |
| NCS@2004-01-02 | NCS | -0.090% | 12.9% | 570 |
| IMMU@2004-01-02 |  | -0.089% | 12.9% | 550 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-07 | HPEw@2015-10-19 | HPE | 0.23202 | -8.2% | -1.8973% | 27.4% |  |
| 2018-12-06 | HPEw@2015-10-19 | HPE | 0.18107 | 6.4% | 1.1670% | -16.9% |  |
| 2018-12-07 | HPQ@2004-01-02 | HPQ | -0.25039 | -4.5% | 1.1362% | -16.4% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | 0.01530 | -64.1% | -0.9801% | 14.2% |  |
| 2018-12-06 | GEF@2004-01-02 | GEF | -0.09174 | -9.8% | 0.9023% | -13.1% |  |
| 2018-12-04 | BRKS@2004-01-02 | BRKS | -0.12264 | -7.2% | 0.8847% | -12.8% |  |
| 2018-12-04 | COHR@2004-01-02 | COHR | 0.13609 | -6.0% | -0.8175% | 11.8% |  |
| 2018-12-06 | HPQ@2004-01-02 | HPQ | -0.20306 | 3.4% | -0.6815% | 9.9% |  |
| 2018-11-09 | ADNT@2016-10-31 | ADNT | 0.02393 | -25.4% | -0.6067% | 8.8% |  |
| 2019-03-20 | NTNX@2016-09-30 | NTNX | 0.08892 | 6.4% | 0.5731% | -8.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 28% of the gross P&L (16% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.69% against -0.77%).
- Against the market: long side 0.23% a year (Sharpe 0.10), short side -1.00% (Sharpe -0.54; positive = its names lagged the market); long share -30%. Raw: long 7.96%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | 0.36% | 0.26 | 0.32 |
| mid | 68% | -0.53% | -0.34 | 0.32 |
| high | 79% | -0.61% | -0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRKS@2004-01-02 | AZTA | -0.183% | 23.7% | 2254 |
| NVDA@2004-01-02 | NVDA | -0.132% | 17.2% | 2259 |
| GFF@2004-01-02 | GFF | 0.112% | -14.5% | 2263 |
| ADNT@2016-10-31 | ADNT | -0.112% | 14.5% | 785 |
| ACET@2004-01-02 | ACET | -0.104% | 13.5% | 585 |
| ATKR@2016-06-10 | ATKR | 0.096% | -12.5% | 907 |
| SNX@2004-01-02 | SNX | -0.094% | 12.2% | 2196 |
| PLCE@2004-01-02 | PLCE | -0.080% | 10.3% | 2267 |
| PANW@2012-07-20 | PANW | -0.078% | 10.1% | 1834 |
| IMMU@2004-01-02 |  | -0.072% | 9.4% | 542 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-28 | ATKR@2016-06-10 | ATKR | 0.07663 | 17.7% | 1.3528% | -17.5% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | 0.01555 | -64.1% | -0.9958% | 12.9% |  |
| 2018-11-26 | BRKS@2004-01-02 | BRKS | -0.14172 | 6.6% | -0.9331% | 12.1% |  |
| 2018-11-28 | BRKS@2004-01-02 | BRKS | -0.15502 | 5.9% | -0.9090% | 11.8% |  |
| 2019-03-20 | NTNX@2016-09-30 | NTNX | 0.10080 | 6.4% | 0.6496% | -8.4% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01192 | 51.9% | 0.6185% | -8.0% |  |
| 2018-11-09 | ADNT@2016-10-31 | ADNT | 0.02380 | -25.4% | -0.6036% | 7.8% |  |
| 2018-11-27 | BRKS@2004-01-02 | BRKS | -0.14243 | 4.1% | -0.5830% | 7.6% |  |
| 2018-11-28 | COHR@2004-01-02 | COHR | 0.16058 | 3.4% | 0.5405% | -7.0% |  |
| 2018-11-16 | GFF@2004-01-02 | GFF | -0.05625 | 8.9% | -0.5019% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.09 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **76,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
