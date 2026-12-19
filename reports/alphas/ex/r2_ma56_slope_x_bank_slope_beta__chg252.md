# r2_ma56_slope_x_bank_slope_beta__chg252

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the 252-session change of the slope only.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.00** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12381% / 11% / -6444% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | -0.35 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.40 | -0.64 |
| residual Sharpe after momentum and reversal | 0.14 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.37 |
| rank IC x 100 | -0.05 | -0.07 |
| IC t-stat | -1.07 | -1.25 |
| P&L t-stat, gross, unsmoothed | -1.28 | -2.08 |
| Sharpe, gross, best-net half-life | 0.00 | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.55 |
| best-net half-life | 60 | 10 |
| style R² | 0.11 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.00 | **0.14** | 0.03 | -0.11 | 0.05 |
| unsmoothed (h0) | -0.40 | -0.50 | 0.04 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.02 | -0.07 | 0.07 | -0.15 | 0.06 | 0.25 | -0.06 | 0.02 | 0.01 | -0.12 | -0.06 | -0.12 | -0.04 | 0.11 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | -0.40 | -2.04% | 0.91% | 7.2% |
| 2 | -0.76 | -0.39 | -1.69% | 0.58% | 4.6% |
| 5 | -0.55 | -0.22 | -1.20% | 0.48% | 3.8% |
| 10 | -0.39 | -0.08 | -0.81% | 0.39% | 3.1% |
| 20 | -0.36 | -0.09 | -0.75% | 0.31% | 2.5% |
| 40 | -0.25 | -0.00 | -0.54% | 0.28% | 2.3% |
| 60 | -0.24 | 0.00 | -0.52% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.08 | -0.07 | -0.07 | -0.07 | -0.07 | -0.06 | -0.06 | -0.05 | -0.06 | -0.05 | -0.05 | -0.04 | -0.05 | -0.04 | -0.04 | -0.04 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.02 | -0.24 | -0.16 | -0.60 | 0.02 | -0.24 |
| 2013 | 0.13 | -0.48 | -0.83 | -0.27 | -1.27 | -0.48 | -0.83 |
| 2014 | -0.01 | 2.30 | 1.98 | 1.12 | 0.52 | 2.30 | 1.98 |
| 2015 | -0.00 | -0.46 | -0.66 | -0.39 | -0.64 | -0.46 | -0.66 |
| 2016 | -0.24 | -0.97 | -1.18 | -1.85 | -2.72 | -0.97 | -1.18 |
| 2017 | 0.03 | 0.44 | 0.03 | -0.42 | -2.08 | 0.44 | 0.03 |
| 2018 | 0.15 | 0.04 | -0.25 | 0.26 | -0.09 | 0.04 | -0.25 |
| 2019 | 0.02 | 0.24 | -0.02 | 1.02 | 0.53 | 0.24 | -0.02 |
| 2020 | -0.10 | 0.02 | -0.16 | -1.27 | -1.54 | 0.02 | -0.16 |
| 2021 | -0.26 | -0.44 | -0.66 | -0.56 | -0.82 | -0.44 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.00

- Top 1% of name-days: 12381% of the gross P&L (11% of the absolute contributions); top 10 names: -6444%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against 0.00%).
- Against the market: long side 0.71% a year (Sharpe 0.15), short side -0.71% (Sharpe -0.15; positive = its names lagged the market); long share 43947%. Raw: long 8.58%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5182% | -0.19% | -0.13 | 0.40 |
| mid | -4676% | -0.17% | -0.10 | 0.33 |
| high | 9958% | 0.36% | 0.20 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EWBC@2004-01-02 | EWBC | 0.180% | 5021.5% | 2517 |
| MOH@2004-01-02 | MOH | 0.167% | 4657.7% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.154% | 4309.7% | 2517 |
| ZION@2004-01-02 | ZION | -0.153% | -4269.5% | 2517 |
| COWN@2006-07-13 | COWN | -0.151% | -4232.5% | 442 |
| FITB@2004-01-02 | FITB | -0.144% | -4033.9% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.137% | -3838.0% | 2412 |
| TCBI@2004-01-02 | TCBI | -0.134% | -3757.5% | 2517 |
| ANAT@2004-01-02 | ANAT | -0.134% | -3732.4% | 2307 |
| AEL@2004-01-02 | AEL | 0.123% | 3430.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00721 | 92.6% | 0.6674% | 1867.4% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.01186 | 47.9% | -0.5683% | -1590.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01011 | 47.8% | 0.4836% | 1353.0% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00799 | 44.0% | -0.3516% | -983.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00635 | 50.4% | 0.3201% | 895.6% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00843 | -34.7% | 0.2922% | 817.5% |  |
| 2020-03-16 | STC@2004-01-02 | STC | -0.01233 | -21.4% | 0.2639% | 738.3% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | -0.00662 | 37.3% | -0.2470% | -691.0% |  |
| 2020-03-16 | COF@2004-01-02 | COF | 0.01033 | -23.9% | -0.2466% | -689.9% |  |
| 2019-08-06 | GLRE@2007-05-24 | GLRE | -0.01057 | 23.1% | -0.2442% | -683.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.92% against -0.89%).
- Against the market: long side 0.29% a year (Sharpe 0.06), short side -1.18% (Sharpe -0.25; positive = its names lagged the market); long share -32%. Raw: long 8.14%, short -9.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | -0.46% | -0.30 | 0.39 |
| mid | 31% | -0.28% | -0.18 | 0.33 |
| high | 17% | -0.15% | -0.09 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EWBC@2004-01-02 | EWBC | 0.176% | -19.9% | 2509 |
| FITB@2004-01-02 | FITB | -0.170% | 19.2% | 2509 |
| ZION@2004-01-02 | ZION | -0.156% | 17.6% | 2509 |
| SIVB@2004-01-02 | SIVB | 0.148% | -16.8% | 2509 |
| AVZ@2004-01-02 | IVZ | 0.141% | -16.0% | 2509 |
| OFG@2004-01-02 | OFG | -0.136% | 15.4% | 2509 |
| MOH@2004-01-02 | MOH | 0.128% | -14.5% | 2509 |
| LPLA@2010-11-18 | LPLA | -0.124% | 14.0% | 1922 |
| FII@2004-01-02 | FHI | -0.124% | 14.0% | 2509 |
| BPOP@2004-01-02 | BPOP | -0.124% | 14.0% | 2404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00687 | 92.6% | 0.6366% | -7.2% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.01175 | 47.9% | -0.5635% | 6.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01035 | 47.8% | 0.4950% | -5.6% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00625 | 50.4% | 0.3150% | -3.6% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -3.3% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00657 | 44.0% | -0.2892% | 3.3% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00744 | -38.7% | -0.2880% | 3.3% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00526 | -54.7% | -0.2880% | 3.3% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00643 | -42.9% | -0.2757% | 3.1% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00732 | -34.7% | 0.2538% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.13 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **73,257**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
