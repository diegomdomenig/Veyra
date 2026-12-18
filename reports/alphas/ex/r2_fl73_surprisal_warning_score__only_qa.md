# r2_fl73_surprisal_warning_score__only_qa

FL73 single component qa: minus the sum over the firm's 10-Q/A events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.33** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.31 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.42 / -0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 502% / 18% / 159% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.51% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.33 | -0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.39 | -0.30 |
| residual Sharpe after momentum and reversal | -0.31 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.42 | -0.34 |
| rank IC x 100 | -0.12 | 0.04 |
| IC t-stat | -1.13 | 0.51 |
| P&L t-stat, gross, unsmoothed | -1.19 | -0.96 |
| Sharpe, gross, best-net half-life | -0.33 | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.33 | **-0.31** | -0.03 | 0.00 | 0.01 |
| unsmoothed (h0) | -0.39 | -0.38 | -0.04 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.01 | 0.00 | -0.02 | -0.00 | -0.06 | -0.04 | -0.05 | -0.06 | 0.10 | 0.05 | 0.09 | -0.01 | -0.06 | 0.03 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.39 | -1.08% | 0.27% | 2.1% |
| 2 | -0.75 | -0.40 | -1.09% | 0.26% | 2.0% |
| 5 | -0.76 | -0.41 | -1.09% | 0.25% | 2.0% |
| 10 | -0.76 | -0.41 | -1.08% | 0.25% | 2.0% |
| 20 | -0.74 | -0.39 | -1.05% | 0.25% | 2.0% |
| 40 | -0.71 | -0.36 | -0.99% | 0.24% | 1.9% |
| 60 | -0.70 | -0.33 | -0.95% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.12 | -0.11 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.09 | -0.08 | -0.08 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -1.15 | -1.69 | -1.73 | -2.31 | -1.15 | -1.69 |
| 2013 | 0.23 | -0.10 | -0.69 | -0.24 | -0.84 | -0.10 | -0.69 |
| 2014 | 0.19 | 0.07 | -0.50 | 0.23 | -0.35 | 0.07 | -0.50 |
| 2015 | 0.02 | -0.05 | -0.49 | 0.00 | -0.45 | -0.05 | -0.49 |
| 2016 | 0.02 | 1.65 | 1.26 | 1.51 | 1.12 | 1.65 | 1.26 |
| 2017 | -0.13 | -1.32 | -1.72 | -1.21 | -1.61 | -1.32 | -1.72 |
| 2018 | 0.18 | 1.09 | 0.74 | 0.86 | 0.51 | 1.09 | 0.74 |
| 2019 | -0.06 | 1.02 | 0.70 | 0.85 | 0.54 | 1.02 | 0.70 |
| 2020 | -0.34 | -1.33 | -1.63 | -1.58 | -1.86 | -1.33 | -1.63 |
| 2021 | -1.20 | -2.37 | -2.67 | -1.93 | -2.24 | -2.37 | -2.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.33

- Top 1% of name-days: 502% of the gross P&L (18% of the absolute contributions); top 10 names: 159%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -0.54% against -0.45%).
- Against the market: long side 0.03% a year (Sharpe 0.04), short side -0.51% (Sharpe -0.37; positive = its names lagged the market); long share -7%. Raw: long 7.90%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.02% | 0.02 | 0.33 |
| mid | 104% | -0.47% | -0.53 | 0.33 |
| high | -0% | 0.00% | 0.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.140% | 30.9% | 2285 |
| NTLA@2016-05-06 | NTLA | -0.101% | 22.4% | 1048 |
| SEDG@2015-03-26 | SEDG | -0.096% | 21.2% | 1449 |
| IMMU@2004-01-02 |  | -0.086% | 18.9% | 926 |
| W@2014-10-02 | W | -0.083% | 18.4% | 1574 |
| PRTA@2012-12-21 | PRTA | -0.075% | 16.6% | 1911 |
| HZNP@2011-07-28 | HZNP | -0.074% | 16.3% | 2016 |
| TEN@2004-01-02 | TEN | 0.073% | -16.1% | 2181 |
| CTRN@2005-05-18 | CTRN | -0.070% | 15.5% | 2517 |
| ZBRA@2004-01-02 | ZBRA | -0.069% | 15.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00235 | 134.8% | -0.3166% | 7.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00314 | 98.0% | -0.3078% | 6.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00285 | 106.0% | -0.3024% | 6.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00299 | 99.8% | -0.2984% | 6.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00238 | 103.9% | -0.2471% | 5.5% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00404 | 59.0% | -0.2386% | 5.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00234 | 92.7% | -0.2165% | 4.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00313 | 69.2% | -0.2162% | 4.8% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00309 | -64.9% | 0.2009% | -4.4% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00276 | -71.8% | 0.1980% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.39

- Top 1% of name-days: 424% of the gross P&L (19% of the absolute contributions); top 10 names: 163%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -0.64% against -0.56%).
- Against the market: long side -0.10% a year (Sharpe -0.13), short side -0.48% (Sharpe -0.32; positive = its names lagged the market); long share 18%. Raw: long 7.77%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | 0.05% | 0.06 | 0.34 |
| mid | 99% | -0.55% | -0.60 | 0.34 |
| high | 10% | -0.06% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.147% | 26.2% | 2285 |
| SEDG@2015-03-26 | SEDG | -0.109% | 19.4% | 1449 |
| NTLA@2016-05-06 | NTLA | -0.104% | 18.6% | 1048 |
| IMMU@2004-01-02 |  | -0.093% | 16.6% | 926 |
| W@2014-10-02 | W | -0.088% | 15.8% | 1574 |
| NTRA@2015-07-02 | NTRA | -0.083% | 14.9% | 838 |
| RUN@2015-08-05 | RUN | -0.074% | 13.1% | 1300 |
| HZNP@2011-07-28 | HZNP | -0.073% | 13.1% | 2016 |
| PRTA@2012-12-21 | PRTA | -0.071% | 12.7% | 1911 |
| CTRN@2005-05-18 | CTRN | -0.070% | 12.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00260 | 134.8% | -0.3500% | 6.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00285 | 106.0% | -0.3023% | 5.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00302 | 99.8% | -0.3015% | 5.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00307 | 98.0% | -0.3011% | 5.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00271 | 103.9% | -0.2815% | 5.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00373 | 72.5% | -0.2706% | 4.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00343 | -75.9% | 0.2606% | -4.7% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00433 | 59.0% | -0.2553% | 4.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00258 | 92.7% | -0.2396% | 4.3% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00298 | 69.2% | -0.2062% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.16 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **63,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
