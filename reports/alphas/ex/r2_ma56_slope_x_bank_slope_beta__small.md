# r2_ma56_slope_x_bank_slope_beta__small

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the main in half S only (the less liquid half by 63-session dollar volume).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.21 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.22 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 11% / 179% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.74 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -2.03 |
| annual return, net of 5 bps | -1.46% |
| daily turnover | 6.5% |
| cost-model cost a year | 5.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.92% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | -0.57 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.24 | -0.65 |
| residual Sharpe after momentum and reversal | -0.21 | -0.66 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.62 |
| rank IC x 100 | -0.03 | -0.09 |
| IC t-stat | -0.72 | -1.84 |
| P&L t-stat, gross, unsmoothed | -0.74 | -2.19 |
| Sharpe, gross, best-net half-life | -0.16 | -0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.88 |
| best-net half-life | 2 | 20 |
| style R² | 0.04 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.16 | **-0.21** | 0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.24 | -0.27 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | 0.01 | -0.10 | 0.10 | -0.08 | -0.00 | -0.04 | -0.03 | 0.01 | 0.04 | -0.08 | 0.03 | -0.04 | -0.02 | 0.04 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.24 | -1.95% | 1.14% | 9.0% |
| 2 | -0.62 | -0.16 | -1.46% | 0.82% | 6.5% |
| 5 | -0.75 | -0.35 | -1.75% | 0.67% | 5.3% |
| 10 | -0.70 | -0.36 | -1.64% | 0.56% | 4.5% |
| 20 | -0.63 | -0.33 | -1.45% | 0.45% | 3.5% |
| 40 | -0.65 | -0.37 | -1.47% | 0.37% | 3.0% |
| 60 | -0.73 | -0.47 | -1.60% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.06 | -0.06 | -0.08 | -0.08 | -0.06 | -0.06 | -0.05 | -0.08 | -0.06 | -0.05 | -0.03 | -0.04 | -0.02 | -0.03 | -0.04 | -0.03 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.66 | 0.30 | 0.61 | 0.18 | 0.66 | 0.30 |
| 2013 | 0.26 | 0.68 | -0.08 | 0.56 | -0.30 | 0.68 | -0.08 |
| 2014 | -0.16 | 0.58 | -0.41 | 0.48 | -0.84 | 0.58 | -0.41 |
| 2015 | 0.08 | 0.04 | -0.74 | 0.13 | -1.09 | 0.04 | -0.74 |
| 2016 | -0.24 | -1.37 | -1.72 | -1.18 | -1.57 | -1.37 | -1.72 |
| 2017 | 0.06 | 1.41 | 1.02 | 1.48 | 0.92 | 1.41 | 1.02 |
| 2018 | -0.00 | 0.13 | -0.21 | 0.01 | -0.60 | 0.13 | -0.21 |
| 2019 | -0.07 | -0.37 | -0.75 | -0.52 | -0.93 | -0.37 | -0.75 |
| 2020 | -0.07 | -1.13 | -1.49 | -1.41 | -1.81 | -1.13 | -1.49 |
| 2021 | -0.23 | -0.57 | -0.90 | -0.77 | -1.11 | -0.57 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.16

- Top 1% of name-days: 47% of the gross P&L (11% of the absolute contributions); top 10 names: 179%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.51% against -0.38%).
- Against the market: long side 0.52% a year (Sharpe 0.09), short side -0.92% (Sharpe -0.16; positive = its names lagged the market); long share -130%. Raw: long 8.41%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | -0.22% | -0.10 | 0.69 |
| mid | 43% | -0.17% | -0.09 | 0.31 |
| high | -0% | 0.00% | 0.14 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FBC@2004-01-02 | FBC | -0.204% | 53.5% | 2265 |
| HBHC@2004-01-02 | HWC | -0.194% | 50.9% | 2517 |
| WDR@2004-01-02 |  | 0.191% | -50.2% | 1180 |
| IBOC@2004-01-02 | IBOC | -0.164% | 42.9% | 2517 |
| OZRK@2004-01-02 | OZK | 0.162% | -42.4% | 1915 |
| COWN@2006-07-13 | COWN | -0.159% | 41.7% | 441 |
| BPFH@2004-01-02 |  | -0.155% | 40.5% | 2411 |
| SC@2014-01-23 | SC | -0.150% | 39.3% | 1278 |
| BPOP@2004-01-02 | BPOP | -0.148% | 38.7% | 2411 |
| SFBS@2014-05-14 | SFBS | 0.136% | -35.7% | 1026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01113 | 92.6% | 1.0311% | -27.1% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.02145 | 47.8% | 1.0257% | -26.9% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01767 | 47.9% | 0.8471% | -22.2% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01310 | 50.4% | 0.6609% | -17.4% |  |
| 2020-02-27 | RDN@2004-01-02 | RDN | 0.19064 | -3.1% | -0.5960% | 15.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00777 | -62.8% | -0.4883% | 12.8% |  |
| 2020-03-19 | FNB@2004-01-02 | FNB | 0.01807 | 26.4% | 0.4776% | -12.5% |  |
| 2020-03-18 | ESGR@2004-01-02 | ESGR | 0.01474 | -31.6% | -0.4659% | 12.2% |  |
| 2020-03-19 | ESGR@2004-01-02 | ESGR | 0.01461 | 31.7% | 0.4636% | -12.2% |  |
| 2020-03-09 | HBHC@2004-01-02 | HWC | 0.01752 | -23.9% | -0.4179% | 11.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: 62% of the gross P&L (10% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.68% against -0.56%).
- Against the market: long side 0.49% a year (Sharpe 0.08), short side -1.07% (Sharpe -0.19; positive = its names lagged the market); long share -83%. Raw: long 8.38%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | -0.19% | -0.09 | 0.70 |
| mid | 66% | -0.37% | -0.21 | 0.30 |
| high | 0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FBC@2004-01-02 | FBC | -0.231% | 41.1% | 2265 |
| BPOP@2004-01-02 | BPOP | -0.193% | 34.4% | 1389 |
| WDR@2004-01-02 |  | 0.188% | -33.4% | 1148 |
| HBHC@2004-01-02 | HWC | -0.178% | 31.6% | 2368 |
| OZRK@2004-01-02 | OZK | 0.177% | -31.4% | 1537 |
| COWN@2006-07-13 | COWN | -0.171% | 30.5% | 441 |
| BOKF@2004-01-02 | BOKF | -0.167% | 29.7% | 2517 |
| ARC@2004-02-12 | HTH | -0.163% | 29.0% | 2517 |
| UMBF@2004-01-02 | UMBF | 0.157% | -27.8% | 2487 |
| SFBS@2014-05-14 | SFBS | 0.152% | -27.0% | 1026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | 0.02157 | 47.8% | 1.0316% | -18.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.01105 | 92.6% | 1.0231% | -18.2% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01759 | 47.9% | 0.8434% | -15.0% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01338 | 50.4% | 0.6747% | -12.0% |  |
| 2020-03-19 | FNB@2004-01-02 | FNB | 0.01777 | 26.4% | 0.4696% | -8.4% |  |
| 2020-03-18 | ESGR@2004-01-02 | ESGR | 0.01481 | -31.6% | -0.4680% | 8.3% |  |
| 2020-03-19 | ESGR@2004-01-02 | ESGR | 0.01442 | 31.7% | 0.4575% | -8.1% |  |
| 2020-03-09 | HBHC@2004-01-02 | HWC | 0.01755 | -23.9% | -0.4187% | 7.5% |  |
| 2020-05-08 | ECPG@2004-01-02 | ECPG | 0.01390 | 29.1% | 0.4037% | -7.2% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.01439 | -26.5% | -0.3817% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.08 | -3.84 |

## Trials

Trials in this window, every evaluation counted: **73,887**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
