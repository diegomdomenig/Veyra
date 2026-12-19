# r2_ma56_slope_x_bank_slope_beta__chg21

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the 21-session change of the slope only.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.14** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.25 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.14 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / -189% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.01 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.22 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.31 | -0.26 |
| residual Sharpe after momentum and reversal | 0.25 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.20 |
| rank IC x 100 | 0.03 | 0.01 |
| IC t-stat | 0.71 | 0.24 |
| P&L t-stat, gross, unsmoothed | -1.01 | -0.81 |
| Sharpe, gross, best-net half-life | 0.14 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.14 | **0.25** | -0.02 | -0.07 | 0.02 |
| unsmoothed (h0) | -0.31 | -0.40 | 0.01 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | -0.05 | 0.02 | -0.05 | -0.08 | -0.04 | 0.18 | -0.04 | -0.00 | 0.04 | -0.04 | 0.02 | -0.02 | -0.07 | 0.05 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | -0.31 | -4.02% | 3.08% | 24.5% |
| 2 | -1.20 | -0.17 | -2.71% | 2.08% | 16.5% |
| 5 | -0.93 | -0.14 | -2.05% | 1.49% | 11.8% |
| 10 | -0.78 | -0.08 | -1.66% | 1.24% | 9.8% |
| 20 | -0.50 | 0.07 | -1.06% | 0.96% | 7.6% |
| 40 | -0.33 | 0.14 | -0.71% | 0.76% | 6.0% |
| 60 | -0.34 | 0.05 | -0.76% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | 0.03 | 0.03 | 0.00 | -0.02 | 0.02 | -0.04 | -0.04 | -0.07 | 0.01 | 0.00 | -0.02 | -0.01 | -0.01 | -0.00 | -0.04 | -0.00 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.75 | 0.19 | 1.41 | -0.80 | 0.75 | 0.19 |
| 2013 | 0.18 | 1.40 | 0.85 | 0.34 | -1.11 | 1.40 | 0.85 |
| 2014 | -0.02 | -0.53 | -1.19 | -0.21 | -2.29 | -0.53 | -1.19 |
| 2015 | -0.07 | -0.89 | -1.41 | -0.92 | -2.01 | -0.89 | -1.41 |
| 2016 | 0.12 | 0.35 | -0.07 | 0.41 | -1.19 | 0.35 | -0.07 |
| 2017 | 0.11 | 0.58 | -0.02 | 0.67 | -1.81 | 0.58 | -0.02 |
| 2018 | 0.33 | -0.75 | -1.44 | 2.62 | 0.50 | -0.75 | -1.44 |
| 2019 | -0.13 | -0.93 | -1.30 | -1.72 | -3.54 | -0.93 | -1.30 |
| 2020 | -0.56 | 0.64 | 0.24 | -2.94 | -3.88 | 0.64 | 0.24 |
| 2021 | 0.21 | 0.54 | 0.18 | 0.97 | -0.46 | 0.54 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.14

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: -189%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.30% against 0.30%).
- Against the market: long side 0.94% a year (Sharpe 0.19), short side -0.66% (Sharpe -0.14; positive = its names lagged the market); long share 338%. Raw: long 8.82%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.09% | 0.06 | 0.40 |
| mid | -54% | -0.16% | -0.11 | 0.33 |
| high | 124% | 0.37% | 0.25 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CIT@2009-12-10 | CIT | -0.165% | -55.6% | 2328 |
| WTFC@2004-01-02 | WTFC | -0.146% | -49.2% | 2517 |
| AMTD@2004-01-02 |  | -0.130% | -43.7% | 2224 |
| ET@2004-01-02 |  | -0.113% | -38.1% | 2140 |
| COF@2004-01-02 | COF | -0.109% | -36.7% | 2517 |
| SC@2014-01-23 | SC | -0.106% | -35.6% | 1278 |
| GWB@2014-10-15 | GWB | 0.105% | 35.2% | 1110 |
| PHC@2004-01-02 | RNST | 0.104% | 34.8% | 2517 |
| HOMB@2006-06-23 | HOMB | 0.102% | 34.3% | 2517 |
| BHL@2004-01-02 | BHLB | -0.102% | -34.2% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-29 | LC@2014-12-11 | LC | -0.02158 | 47.8% | -1.0320% | -34.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00649 | 92.6% | 0.6015% | 20.3% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01239 | 47.9% | 0.5937% | 20.0% |  |
| 2020-03-13 | AMTD@2004-01-02 | AMTD | 0.02108 | 19.2% | 0.4049% | 13.6% |  |
| 2020-03-24 | AXP@2004-01-02 | AXP | -0.01832 | 21.9% | -0.4008% | -13.5% |  |
| 2020-03-24 | LNC@2004-01-02 | LNC | 0.01174 | 31.7% | 0.3723% | 12.5% |  |
| 2019-08-06 | GLRE@2007-05-24 | GLRE | -0.01599 | 23.1% | -0.3694% | -12.4% |  |
| 2018-03-23 | UBSH@2004-01-02 | UBSH | -0.08930 | -4.1% | 0.3656% | 12.3% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00781 | 44.0% | -0.3437% | -11.6% |  |
| 2017-03-21 | WSFS@2004-01-02 | WSFS | 0.06303 | -5.2% | -0.3271% | -11.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.62% against -0.69%).
- Against the market: long side 0.09% a year (Sharpe 0.02), short side -0.79% (Sharpe -0.17; positive = its names lagged the market); long share -13%. Raw: long 8.07%, short -8.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.19% | -0.13 | 0.39 |
| mid | -25% | 0.17% | 0.11 | 0.33 |
| high | 97% | -0.67% | -0.43 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CNS@2004-08-13 | CNS | 0.125% | -18.1% | 2474 |
| TCBI@2004-01-02 | TCBI | 0.096% | -14.0% | 2474 |
| NTRS@2004-01-02 | NTRS | 0.090% | -13.0% | 2474 |
| SFG@2004-01-02 |  | -0.082% | 12.0% | 1046 |
| AMTD@2004-01-02 |  | -0.082% | 11.9% | 2189 |
| VCG@2005-02-09 | WIN | -0.081% | 11.8% | 498 |
| AVZ@2004-01-02 | IVZ | 0.076% | -11.0% | 2474 |
| LNC@2004-01-02 | LNC | -0.076% | 11.0% | 2474 |
| FTN@2004-01-02 | FHN | -0.074% | 10.8% | 2474 |
| GLRE@2007-05-24 | GLRE | -0.074% | 10.7% | 2146 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00687 | 92.6% | -0.6366% | 9.3% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | -0.01175 | 47.9% | -0.5635% | 8.2% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01035 | 47.8% | -0.4950% | 7.2% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00625 | 50.4% | 0.3150% | -4.6% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -4.3% |  |
| 2018-01-22 | VR@2007-07-25 | VR | 0.00657 | 44.0% | 0.2892% | -4.2% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00744 | -38.7% | -0.2880% | 4.2% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00526 | -54.7% | -0.2880% | 4.2% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00643 | -42.9% | -0.2757% | 4.0% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00732 | -34.7% | 0.2538% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.03 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **74,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
