# r2_ma56_slope_x_bank_slope_beta__strong

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the main only on sessions with |state| >= 1 (no position otherwise).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.21 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 11% / 81% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.27.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.26 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.26 |
| residual Sharpe after momentum and reversal | -0.05 | -0.41 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.29 |
| rank IC x 100 | -0.05 | -0.07 |
| IC t-stat | -0.78 | -0.93 |
| P&L t-stat, gross, unsmoothed | -0.71 | -0.83 |
| Sharpe, gross, best-net half-life | -0.18 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.65 |
| best-net half-life | 60 | 0 |
| style R² | 0.11 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.18 | **-0.05** | 0.02 | -0.10 | 0.04 |
| unsmoothed (h0) | -0.22 | -0.37 | 0.04 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.03 | -0.08 | 0.07 | -0.15 | 0.04 | 0.22 | -0.07 | 0.00 | 0.02 | -0.12 | -0.05 | -0.11 | -0.06 | 0.11 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.22 | -1.41% | 0.87% | 6.9% |
| 2 | -0.87 | -0.50 | -1.63% | 0.53% | 4.2% |
| 5 | -0.73 | -0.43 | -1.43% | 0.41% | 3.2% |
| 10 | -0.64 | -0.37 | -1.29% | 0.36% | 2.8% |
| 20 | -0.72 | -0.46 | -1.47% | 0.31% | 2.5% |
| 40 | -0.53 | -0.28 | -1.04% | 0.27% | 2.1% |
| 60 | -0.43 | -0.18 | -0.86% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.08 | -0.13 | -0.09 | -0.08 | -0.09 | -0.09 | -0.12 | -0.14 | -0.12 | -0.10 | -0.09 | -0.10 | -0.08 | -0.08 | -0.08 | -0.06 | -0.10 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.10 | -0.35 | 0.65 | -0.18 | -0.10 | -0.35 |
| 2013 | 0.06 | 0.15 | -0.19 | -0.19 | -0.57 | 0.15 | -0.19 |
| 2014 | -0.22 | 1.49 | 1.18 | -0.10 | -1.55 | 1.49 | 1.18 |
| 2015 | 0.05 | -0.71 | -0.93 | 0.03 | -0.64 | -0.71 | -0.93 |
| 2016 | -0.27 | -1.12 | -1.34 | -1.50 | -2.11 | -1.12 | -1.34 |
| 2017 | 0.01 | -0.62 | -1.00 | 0.39 | -0.51 | -0.62 | -1.00 |
| 2018 | 0.24 | 0.09 | -0.20 | 0.36 | -0.56 | 0.09 | -0.20 |
| 2019 | -0.05 | 0.15 | -0.11 | 0.31 | -0.10 | 0.15 | -0.11 |
| 2020 | -0.04 | -0.07 | -0.28 | -0.77 | -1.21 | -0.07 | -0.28 |
| 2021 | -0.13 | -0.33 | -0.55 | -0.11 | -0.54 | -0.33 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.18

- Top 1% of name-days: -50% of the gross P&L (11% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.40% against -0.36%).
- Against the market: long side 0.31% a year (Sharpe 0.06), short side -0.67% (Sharpe -0.14; positive = its names lagged the market); long share -83%. Raw: long 8.56%, short -8.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | -0.34% | -0.24 | 0.39 |
| mid | 48% | -0.17% | -0.09 | 0.31 |
| high | -43% | 0.16% | 0.09 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FITB@2004-01-02 | FITB | -0.166% | 46.4% | 2422 |
| MOH@2004-01-02 | MOH | 0.161% | -45.1% | 2422 |
| COWN@2006-07-13 | COWN | -0.152% | 42.6% | 442 |
| BPOP@2004-01-02 | BPOP | -0.138% | 38.7% | 2317 |
| EWBC@2004-01-02 | EWBC | 0.137% | -38.3% | 2422 |
| ZION@2004-01-02 | ZION | -0.126% | 35.3% | 2422 |
| OFG@2004-01-02 | OFG | -0.125% | 35.1% | 2422 |
| SIVB@2004-01-02 | SIVB | 0.123% | -34.3% | 2422 |
| TCBI@2004-01-02 | TCBI | -0.121% | 33.9% | 2422 |
| MWD@2004-01-02 | MS | 0.119% | -33.3% | 2422 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00715 | 92.6% | 0.6617% | -18.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01106 | 47.8% | 0.5290% | -14.8% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.01040 | 47.9% | -0.4983% | 14.0% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00912 | 50.4% | 0.4602% | -12.9% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00792 | 44.0% | -0.3489% | 9.8% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.00847 | 33.0% | 0.2798% | -7.8% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00506 | -54.7% | -0.2767% | 7.8% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00423 | -62.8% | -0.2657% | 7.4% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | -0.00685 | 37.3% | -0.2557% | 7.2% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00777 | -32.8% | 0.2549% | -7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 73% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.45% against -0.40%).
- Against the market: long side -0.95% a year (Sharpe -0.26), short side 0.54% (Sharpe 0.15; positive = its names lagged the market); long share 233%. Raw: long 3.53%, short -3.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.12% | -0.11 | 0.22 |
| mid | 26% | -0.10% | -0.09 | 0.19 |
| high | 44% | -0.18% | -0.13 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FITB@2004-01-02 | FITB | -0.105% | 26.3% | 1425 |
| MOH@2004-01-02 | MOH | 0.098% | -24.6% | 1425 |
| SFG@2004-01-02 |  | 0.082% | -20.4% | 476 |
| FBC@2004-01-02 | FBC | -0.079% | 19.8% | 1250 |
| TROW@2004-01-02 | TROW | 0.074% | -18.5% | 1425 |
| CBSH@2004-01-02 | CBSH | 0.073% | -18.2% | 1425 |
| CBOE@2010-06-15 | CBOE | -0.072% | 18.0% | 1250 |
| ZION@2004-01-02 | ZION | -0.070% | 17.6% | 1425 |
| RDN@2004-01-02 | RDN | -0.070% | 17.4% | 1250 |
| MTG@2004-01-02 | MTG | -0.068% | 17.0% | 1250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00687 | 92.6% | 0.6366% | -15.9% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01175 | 47.9% | 0.5635% | -14.1% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01035 | 47.8% | 0.4950% | -12.4% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -7.4% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00744 | -38.7% | -0.2880% | 7.2% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00526 | -54.7% | -0.2880% | 7.2% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00643 | -42.9% | -0.2757% | 6.9% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00732 | -34.7% | 0.2538% | -6.4% |  |
| 2020-03-19 | FNB@2004-01-02 | FNB | 0.00957 | 26.4% | 0.2530% | -6.3% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00640 | 38.8% | 0.2484% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.15 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **73,943**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
