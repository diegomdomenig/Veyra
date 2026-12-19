# r2_ma56_slope_x_bank_slope_beta__bank

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): banks only (SIC2 60).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.52** |
| Sharpe, gross, unsmoothed | -0.77 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.57 / -0.81 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.56 / -0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 10% / 66% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.60 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0066 / -2.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / -1.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.52 | -1.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.77 | -1.20 |
| residual Sharpe after momentum and reversal | -0.57 | -1.11 |
| Sharpe, gross, returns clipped at ±30% | -0.56 | -1.09 |
| rank IC x 100 | -0.09 | -0.19 |
| IC t-stat | -2.60 | -4.25 |
| P&L t-stat, gross, unsmoothed | -2.41 | -3.83 |
| Sharpe, gross, best-net half-life | -0.52 | -1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -1.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.52 | **-0.57** | 0.00 | 0.04 | 0.00 |
| unsmoothed (h0) | -0.77 | -0.81 | 0.00 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | 0.01 | -0.16 | 0.14 | -0.07 | -0.02 | -0.06 | -0.02 | -0.00 | 0.01 | -0.03 | -0.01 | -0.05 | -0.00 | 0.05 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.77 | -3.08% | 1.01% | 8.0% |
| 2 | -1.18 | -0.77 | -2.83% | 0.74% | 5.9% |
| 5 | -1.22 | -0.85 | -2.92% | 0.63% | 5.0% |
| 10 | -1.08 | -0.75 | -2.60% | 0.55% | 4.4% |
| 20 | -0.97 | -0.68 | -2.31% | 0.45% | 3.6% |
| 40 | -0.87 | -0.61 | -2.04% | 0.38% | 3.0% |
| 60 | -0.77 | -0.52 | -1.79% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.10 | -0.10 | -0.11 | -0.11 | -0.12 | -0.12 | -0.11 | -0.13 | -0.11 | -0.10 | -0.08 | -0.06 | -0.04 | -0.07 | -0.08 | -0.09 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.64 | 0.41 | 0.07 | -0.24 | 0.64 | 0.41 |
| 2013 | 0.05 | -2.27 | -2.61 | -0.50 | -1.24 | -2.27 | -2.61 |
| 2014 | -0.06 | 0.96 | 0.59 | 1.02 | -0.37 | 0.96 | 0.59 |
| 2015 | -0.17 | -0.91 | -1.33 | -1.70 | -2.93 | -0.91 | -1.33 |
| 2016 | -0.20 | -0.69 | -0.92 | -1.68 | -1.99 | -0.69 | -0.92 |
| 2017 | -0.04 | -0.71 | -1.10 | -0.94 | -1.46 | -0.71 | -1.10 |
| 2018 | -0.10 | -0.82 | -1.05 | -0.93 | -1.40 | -0.82 | -1.05 |
| 2019 | -0.02 | 0.10 | -0.14 | -0.16 | -0.50 | 0.10 | -0.14 |
| 2020 | -0.20 | -1.08 | -1.28 | -1.68 | -2.07 | -1.08 | -1.28 |
| 2021 | -0.11 | -0.34 | -0.54 | -0.22 | -0.52 | -0.34 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.52

- Top 1% of name-days: -35% of the gross P&L (10% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe -0.56 (return a year -1.28% against -1.20%).
- Against the market: long side -0.08% a year (Sharpe -0.01), short side -1.14% (Sharpe -0.15; positive = its names lagged the market); long share 6%. Raw: long 7.81%, short -9.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.30% | -0.15 | 0.50 |
| mid | -1% | 0.02% | 0.01 | 0.30 |
| high | 77% | -0.92% | -0.74 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZION@2004-01-02 | ZION | -0.437% | 36.4% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.430% | -35.8% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.358% | -29.8% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.288% | 24.0% | 2412 |
| FITB@2004-01-02 | FITB | -0.220% | 18.3% | 2517 |
| BPFH@2004-01-02 |  | -0.219% | 18.2% | 2411 |
| BMO@2004-01-02 | BMO | -0.216% | 18.0% | 1341 |
| BNS@2004-01-02 | BNS | -0.203% | 16.9% | 1593 |
| CPF@2004-01-02 | CPF | -0.203% | 16.9% | 442 |
| ISBC@2005-10-12 | ISBC | 0.201% | -16.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01333 | 92.6% | 1.2341% | -10.3% |  |
| 2020-03-19 | WTFC@2004-01-02 | WTFC | -0.02878 | 24.4% | -0.7008% | 5.8% |  |
| 2020-03-16 | WTFC@2004-01-02 | WTFC | -0.02850 | -22.1% | 0.6285% | -5.2% |  |
| 2020-03-19 | FNB@2004-01-02 | FNB | 0.02238 | 26.4% | 0.5914% | -4.9% |  |
| 2020-03-18 | CIT@2009-12-10 | CIT | -0.02410 | -24.3% | 0.5870% | -4.9% |  |
| 2020-03-18 | WTFC@2004-01-02 | WTFC | -0.02900 | -20.0% | 0.5794% | -4.8% |  |
| 2020-03-09 | CIT@2009-12-10 | CIT | -0.02241 | -23.9% | 0.5357% | -4.5% |  |
| 2020-03-24 | CIT@2009-12-10 | CIT | -0.02349 | 22.5% | -0.5283% | 4.4% |  |
| 2020-11-09 | EWBC@2004-01-02 | EWBC | 0.02251 | 22.5% | 0.5063% | -4.2% |  |
| 2020-03-17 | GWB@2014-10-15 | GWB | 0.02318 | 21.7% | 0.5041% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.77

- Top 1% of name-days: -5% of the gross P&L (10% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe -0.81 (return a year -1.90% against -1.82%).
- Against the market: long side -0.43% a year (Sharpe -0.06), short side -1.40% (Sharpe -0.19; positive = its names lagged the market); long share 23%. Raw: long 7.45%, short -9.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.06% | -0.03 | 0.49 |
| mid | 24% | -0.44% | -0.20 | 0.31 |
| high | 73% | -1.32% | -0.79 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EWBC@2004-01-02 | EWBC | 0.481% | -26.4% | 2517 |
| ZION@2004-01-02 | ZION | -0.420% | 23.1% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.365% | -20.0% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.313% | 17.2% | 2412 |
| BMO@2004-01-02 | BMO | -0.286% | 15.7% | 1341 |
| FBC@2004-01-02 | FBC | -0.281% | 15.4% | 2266 |
| FITB@2004-01-02 | FITB | -0.268% | 14.7% | 2517 |
| OZRK@2004-01-02 | OZK | 0.231% | -12.7% | 2517 |
| BNS@2004-01-02 | BNS | -0.228% | 12.5% | 1593 |
| EEFT@2004-01-02 | EEFT | -0.224% | 12.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01359 | 92.6% | 1.2586% | -6.9% |  |
| 2020-11-09 | ZION@2004-01-02 | ZION | -0.02187 | 23.9% | -0.5224% | 2.9% |  |
| 2020-03-19 | WTFC@2004-01-02 | WTFC | -0.02132 | 24.4% | -0.5192% | 2.9% |  |
| 2020-03-16 | CUBI@2013-05-16 | CUBI | 0.02236 | -22.6% | -0.5050% | 2.8% |  |
| 2020-03-16 | COF@2004-01-02 | COF | -0.02109 | -23.9% | 0.5034% | -2.8% |  |
| 2020-11-09 | EWBC@2004-01-02 | EWBC | 0.02233 | 22.5% | 0.5024% | -2.8% |  |
| 2020-03-16 | WTFC@2004-01-02 | WTFC | -0.02137 | -22.1% | 0.4714% | -2.6% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.01736 | -26.5% | -0.4604% | 2.5% |  |
| 2020-03-18 | WTFC@2004-01-02 | WTFC | -0.02289 | -20.0% | 0.4573% | -2.5% |  |
| 2020-03-18 | CIT@2009-12-10 | CIT | -0.01841 | -24.3% | 0.4483% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.16 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **73,691**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
