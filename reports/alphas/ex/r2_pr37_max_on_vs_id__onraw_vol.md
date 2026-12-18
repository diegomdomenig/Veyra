# r2_pr37_max_on_vs_id__onraw_vol

Minus overnight MAX, risk-equalised sizing.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.78 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.74 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.39% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.23 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.75 | 0.23 |
| residual Sharpe after momentum and reversal | 0.78 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.21 |
| rank IC x 100 | 0.12 | -0.06 |
| IC t-stat | 1.49 | -0.63 |
| P&L t-stat, gross, unsmoothed | 2.28 | 0.77 |
| Sharpe, gross, best-net half-life | 0.54 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.32 |
| best-net half-life | 20 | 10 |
| style R² | 0.26 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.75 | **0.78** | -0.04 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.75 | 0.71 | -0.03 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.15 | 0.04 | 0.07 | -0.05 | 0.23 | -0.27 | 0.09 | 0.05 | -0.13 | -0.05 | -0.08 | -0.07 | -0.09 | 0.07 | 0.26 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.75 | -1.49% | 2.26% | 17.9% |
| 2 | -0.43 | 0.75 | -0.58% | 1.36% | 10.8% |
| 5 | -0.21 | 0.74 | -0.29% | 1.09% | 8.6% |
| 10 | -0.10 | 0.67 | -0.15% | 0.91% | 7.2% |
| 20 | -0.08 | 0.54 | -0.13% | 0.74% | 5.9% |
| 40 | -0.11 | 0.40 | -0.19% | 0.60% | 4.8% |
| 60 | -0.15 | 0.32 | -0.25% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.13 | 0.14 | 0.07 | 0.07 | 0.04 | 0.04 | 0.05 | 0.05 | 0.04 | 0.03 | -0.00 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | -0.03 | -1.67 | 0.09 | -2.51 | 0.04 | -0.83 |
| 2013 | 0.13 | 0.68 | -1.11 | 0.56 | -2.30 | 0.22 | -0.68 |
| 2014 | 0.30 | 2.17 | 0.15 | 1.71 | -1.50 | 1.92 | 0.95 |
| 2015 | -0.08 | 0.45 | -1.16 | 0.29 | -2.24 | -0.39 | -1.22 |
| 2016 | -0.10 | 0.20 | -1.25 | 0.35 | -2.01 | 0.08 | -0.68 |
| 2017 | -0.02 | 0.02 | -1.67 | 0.24 | -2.42 | -0.17 | -1.01 |
| 2018 | 0.19 | 2.41 | 0.87 | 2.35 | -0.05 | 2.30 | 1.53 |
| 2019 | -0.13 | -0.24 | -1.73 | -0.72 | -3.06 | 1.43 | 0.60 |
| 2020 | 1.00 | 2.27 | 1.62 | 2.64 | 1.64 | 1.28 | 0.92 |
| 2021 | -0.40 | -0.57 | -1.42 | -0.80 | -2.20 | -0.68 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.75

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.00% against 1.03%).
- Against the market: long side 0.58% a year (Sharpe 0.38), short side 0.49% (Sharpe 0.36; positive = its names lagged the market); long share 54%. Raw: long 8.41%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.10% | 0.13 | 0.32 |
| mid | 47% | 0.48% | 0.65 | 0.33 |
| high | 44% | 0.45% | 0.59 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.028% | 2.8% | 2473 |
| ASF@2004-01-02 | NSP | -0.025% | -2.5% | 2517 |
| GME@2004-01-02 | GME | -0.022% | -2.1% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.022% | 2.1% | 1742 |
| EXPE@2005-08-09 | EXPE | 0.021% | 2.1% | 2517 |
| TDSC@2004-01-02 | DDD | -0.020% | -2.0% | 2434 |
| UBNT@2011-10-14 | UI | 0.020% | 2.0% | 2307 |
| GNRC@2010-02-11 | GNRC | -0.019% | -1.9% | 2517 |
| NDSN@2004-01-02 | NDSN | 0.019% | 1.8% | 2517 |
| HUM@2004-01-02 | HUM | 0.019% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1308% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00058 | 172.2% | -0.0996% | -1.0% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00145 | 58.5% | 0.0847% | 0.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00115 | 72.9% | 0.0836% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00036 | 230.9% | 0.0820% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00084 | 95.1% | -0.0797% | -0.8% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | -0.00195 | -38.7% | 0.0755% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00025 | 295.4% | 0.0750% | 0.7% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00144 | 51.2% | 0.0736% | 0.7% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00165 | -42.7% | 0.0707% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 37% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.01% against 1.01%).
- Against the market: long side 0.60% a year (Sharpe 0.39), short side 0.46% (Sharpe 0.33; positive = its names lagged the market); long share 57%. Raw: long 8.44%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.09% | 0.12 | 0.32 |
| mid | 49% | 0.50% | 0.68 | 0.33 |
| high | 42% | 0.42% | 0.57 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASF@2004-01-02 | NSP | -0.028% | -2.8% | 2517 |
| STMP@2004-01-02 |  | 0.026% | 2.6% | 2469 |
| EXPE@2005-08-09 | EXPE | 0.023% | 2.3% | 2517 |
| GME@2004-01-02 | GME | -0.020% | -2.0% | 2285 |
| TDSC@2004-01-02 | DDD | -0.020% | -2.0% | 2434 |
| FLS@2004-01-02 | FLS | 0.019% | 1.9% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.019% | 1.9% | 1742 |
| IART@2004-01-02 | IART | 0.019% | 1.8% | 2517 |
| GNRC@2010-02-11 | GNRC | -0.018% | -1.8% | 2517 |
| UNH@2004-01-02 | UNH | 0.018% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1316% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00056 | 172.2% | -0.0965% | -1.0% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00130 | 58.5% | 0.0762% | 0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00075 | 96.0% | -0.0723% | -0.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00079 | 89.7% | -0.0705% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00030 | 230.9% | 0.0696% | 0.7% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00163 | -42.7% | 0.0695% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00023 | 295.4% | 0.0689% | 0.7% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | -0.00177 | -38.7% | 0.0685% | 0.7% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00133 | 51.2% | 0.0679% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.09 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **20,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
