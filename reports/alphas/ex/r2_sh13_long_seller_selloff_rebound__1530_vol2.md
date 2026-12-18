# r2_sh13_long_seller_selloff_rebound__1530_vol2

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30 form, volume at least 2 times normal (threshold plateau).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 202% / 49% / -4% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0065 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.38 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.94 |
| residual Sharpe after momentum and reversal | 0.79 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 1.02 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.17 | 0.24 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.79 |
| Sharpe, gross, best-net half-life | 0.46 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.05 |
| best-net half-life | 40 | 40 |
| style R² | 0.41 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.79** | 0.08 | 0.32 | 0.05 |
| unsmoothed (h0) | 0.97 | 0.79 | 0.08 | 0.32 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | -0.17 | -0.02 | 0.03 | 0.10 | -0.36 | -0.43 | -0.05 | 0.11 | 0.14 | 0.22 | 0.26 | 0.21 | -0.03 | 0.41 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.38 | 0.97 | -12.93% | 17.94% | 142.4% |
| 2 | -1.03 | 0.83 | -3.31% | 5.73% | 45.5% |
| 5 | -0.50 | 0.71 | -1.31% | 2.91% | 23.1% |
| 10 | -0.20 | 0.66 | -0.48% | 1.79% | 14.2% |
| 20 | -0.05 | 0.57 | -0.12% | 1.18% | 9.4% |
| 40 | -0.02 | 0.46 | -0.05% | 0.85% | 6.8% |
| 60 | -0.03 | 0.41 | -0.07% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.07 | -0.33 | -0.10 | 0.15 | 0.20 | 0.20 | 0.15 | 0.12 | 0.26 | 0.15 | 0.31 | 0.23 | 0.09 | 0.21 | 0.42 | 0.42 | 0.19 | 0.27 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 1.12 | -3.08 | 1.12 | -3.08 | 2.78 | 2.03 |
| 2013 | 0.17 | 0.73 | -3.66 | 0.73 | -3.66 | -0.50 | -1.26 |
| 2014 | 1.15 | 0.09 | -3.79 | 0.09 | -3.79 | -0.42 | -0.91 |
| 2015 | 0.46 | 0.67 | -2.29 | 0.67 | -2.29 | 0.01 | -0.52 |
| 2016 | -0.48 | 1.86 | -1.58 | 1.86 | -1.58 | 1.92 | 1.22 |
| 2017 | -0.07 | 0.55 | -2.97 | 0.55 | -2.97 | 0.47 | -0.33 |
| 2018 | -1.54 | 4.04 | -0.13 | 4.04 | -0.13 | 1.55 | 0.71 |
| 2019 | 0.14 | 1.98 | -1.47 | 1.98 | -1.47 | 0.95 | 0.18 |
| 2020 | 0.44 | -0.21 | -2.41 | -0.21 | -2.41 | -0.15 | -0.39 |
| 2021 | -0.69 | 0.12 | -3.20 | 0.12 | -3.20 | 0.77 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 202% of the gross P&L (49% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 5.55% against 5.26%).
- Against the market: long side 4.89% a year (Sharpe 0.85), short side 0.37% (Sharpe 0.22; positive = its names lagged the market); long share 93%. Raw: long 12.79%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.80% | 0.25 | 0.35 |
| mid | 49% | 2.59% | 0.75 | 0.34 |
| high | 36% | 1.87% | 0.72 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRGO@2004-01-02 | PRGO | 0.237% | 4.5% | 2515 |
| WTW@2004-01-02 | WW | -0.185% | -3.5% | 2409 |
| IMMU@2004-01-02 |  | 0.181% | 3.4% | 920 |
| STRP@2013-08-01 |  | -0.166% | -3.2% | 558 |
| LOCK@2012-10-03 |  | -0.157% | -3.0% | 844 |
| TBPH@2014-06-03 | TBPH | -0.145% | -2.8% | 1305 |
| ESPR@2013-06-26 | ESPR | 0.142% | 2.7% | 1761 |
| TTS@2012-08-22 | TTS | -0.139% | -2.6% | 1422 |
| GWB@2014-10-15 | GWB | -0.133% | -2.5% | 1573 |
| ENPH@2012-03-30 | ENPH | 0.129% | 2.5% | 988 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-26 | PRGO@2004-01-02 | PRGO | 0.19815 | 11.5% | 2.2801% | 4.3% |  |
| 2015-01-02 | LOCK@2012-10-03 | LOCK | 0.11984 | -14.2% | -1.6963% | -3.2% |  |
| 2020-06-18 | ENPH@2012-03-30 | ENPH | 0.09460 | 17.1% | 1.6187% | 3.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01541 | 99.8% | 1.5375% | 2.9% |  |
| 2015-01-02 | WTW@2004-01-02 | WTW | 0.10518 | -13.3% | -1.4015% | -2.7% |  |
| 2016-07-26 | STRP@2013-08-01 | STRP | 0.04727 | -27.4% | -1.2976% | -2.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01690 | 74.1% | 1.2534% | 2.4% |  |
| 2021-12-28 | BBIO@2019-06-27 | BBIO | 0.06339 | 18.0% | 1.1419% | 2.2% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.01758 | -58.4% | -1.0274% | -2.0% |  |
| 2015-10-13 | HTWR@2009-02-25 | HTWR | 0.05070 | -20.0% | -1.0156% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.04 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **43,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
