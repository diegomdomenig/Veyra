# r2_ow23_forced_vs_chosen_selling__forced_cnt

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); number of forced sellers.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 456% / 13% / -2% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -1.36 |
| IC t-stat (Newey-West, 10 lags) | -4.15 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | -0.0043 / -3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.16% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: -0.14.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.04 |
| residual Sharpe after momentum and reversal | 0.45 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.12 |
| rank IC x 100 | -0.44 | 0.57 |
| IC t-stat | -4.15 | 2.79 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.12 |
| Sharpe, gross, best-net half-life | 0.10 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.08 |
| best-net half-life | 2 | 60 |
| style R² | 0.69 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.45** | -0.36 | 0.11 | 0.56 |
| unsmoothed (h0) | 0.17 | 0.45 | -0.36 | 0.11 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.21 | -0.15 | -0.21 | 0.26 | 0.06 | -0.67 | -0.11 | -0.37 | -0.28 | 0.38 | 0.39 | 0.25 | 0.28 | -0.27 | 0.69 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.17 | -0.76% | 0.90% | 7.1% |
| 2 | -0.25 | 0.10 | -0.56% | 0.52% | 4.1% |
| 5 | -0.27 | 0.03 | -0.60% | 0.41% | 3.3% |
| 10 | -0.29 | -0.01 | -0.64% | 0.36% | 2.8% |
| 20 | -0.31 | -0.06 | -0.69% | 0.32% | 2.5% |
| 40 | -0.34 | -0.10 | -0.75% | 0.28% | 2.2% |
| 60 | -0.36 | -0.12 | -0.77% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.44 | -0.45 | -0.46 | -0.47 | -0.48 | -0.49 | -0.48 | -0.48 | -0.48 | -0.48 | -0.49 | -0.50 | -0.50 | -0.49 | -0.49 | -0.51 | -0.51 | -0.51 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | 0.26 | -0.41 | 0.26 | -0.41 | 0.20 | -0.25 |
| 2013 | 0.04 | 1.51 | 0.70 | 1.51 | 0.70 | 1.37 | 0.85 |
| 2014 | -0.34 | -0.08 | -0.92 | -0.08 | -0.92 | -0.23 | -0.79 |
| 2015 | -0.78 | -0.83 | -1.40 | -0.83 | -1.40 | -0.88 | -1.26 |
| 2016 | 0.09 | 1.84 | 1.18 | 1.84 | 1.18 | 1.84 | 1.41 |
| 2017 | -0.71 | -0.56 | -1.33 | -0.56 | -1.33 | -0.51 | -1.03 |
| 2018 | -0.63 | -0.76 | -1.34 | -0.76 | -1.34 | -0.80 | -1.18 |
| 2019 | -0.50 | -0.06 | -0.52 | -0.06 | -0.52 | -0.08 | -0.38 |
| 2020 | -0.67 | 0.25 | -0.02 | 0.25 | -0.02 | -0.05 | -0.25 |
| 2021 | -0.55 | 0.50 | 0.05 | 0.50 | 0.05 | 0.55 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: 456% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.29% against 0.39%).
- Against the market: long side 0.12% a year (Sharpe 0.11), short side 0.24% (Sharpe 0.16; positive = its names lagged the market); long share 34%. Raw: long 7.99%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 432% | 1.69% | 0.66 | 0.27 |
| mid | -638% | -2.49% | -0.84 | 0.29 |
| high | 306% | 1.20% | 0.64 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DIS@2004-01-02 | DIS | 0.040% | 10.3% | 2517 |
| W@2014-10-02 | W | -0.040% | -10.1% | 1574 |
| TSLA@2010-06-29 | TSLA | -0.038% | -9.8% | 2517 |
| UBNT@2011-10-14 | UI | -0.038% | -9.7% | 2307 |
| MRNA@2018-12-07 | MRNA | -0.037% | -9.6% | 525 |
| REGN@2004-01-02 | REGN | -0.037% | -9.4% | 2517 |
| QCOM@2004-01-02 | QCOM | 0.036% | 9.3% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.036% | 9.2% | 2517 |
| BAC@2004-01-02 | BAC | 0.036% | 9.1% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.035% | 9.1% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00243 | 103.9% | -0.2526% | -6.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00138 | 172.2% | 0.2378% | 6.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00121 | 168.1% | 0.2033% | 5.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1703% | 4.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1544% | -4.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00231 | 61.9% | -0.1430% | -3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00090 | 146.0% | 0.1315% | 3.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.00250 | 52.5% | 0.1315% | 3.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00233 | -55.0% | 0.1282% | 3.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00137 | 92.5% | 0.1269% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.86 | -0.50 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **25,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
