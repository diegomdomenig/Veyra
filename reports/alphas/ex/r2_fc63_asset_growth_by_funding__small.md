# r2_fc63_asset_growth_by_funding__small

The main in the smaller half by market cap (previous session); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -294% / 13% / -36% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 3.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 6.4% |
| cost-model cost a year | 4.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.11% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | -0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | -0.09 |
| residual Sharpe after momentum and reversal | 0.23 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.03 |
| rank IC x 100 | 0.28 | 0.30 |
| IC t-stat | 3.86 | 3.43 |
| P&L t-stat, gross, unsmoothed | 0.44 | -0.27 |
| Sharpe, gross, best-net half-life | 0.14 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.29 |
| best-net half-life | 0 | 60 |
| style R² | 0.29 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.23** | -0.04 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.14 | 0.23 | -0.04 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | -0.35 | 0.07 | 0.02 | -0.22 | -0.09 | 0.07 | -0.13 | 0.20 | 0.11 | 0.10 | 0.45 | 0.12 | -0.16 | 0.29 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.14 | -0.56% | 0.80% | 6.4% |
| 2 | -0.18 | 0.06 | -0.60% | 0.55% | 4.4% |
| 5 | -0.19 | 0.03 | -0.64% | 0.48% | 3.8% |
| 10 | -0.23 | -0.02 | -0.76% | 0.44% | 3.5% |
| 20 | -0.26 | -0.06 | -0.85% | 0.40% | 3.2% |
| 40 | -0.24 | -0.05 | -0.77% | 0.37% | 2.9% |
| 60 | -0.22 | -0.03 | -0.69% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.25 | 0.24 | 0.25 | 0.24 | 0.25 | 0.24 | 0.23 | 0.24 | 0.24 | 0.23 | 0.25 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.21 | 0.21 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -0.75 | -1.24 | -0.75 | -1.24 | -0.75 | -1.24 |
| 2013 | 0.14 | -0.01 | -0.39 | -0.01 | -0.39 | -0.01 | -0.39 |
| 2014 | 0.54 | 0.16 | -0.13 | 0.16 | -0.13 | 0.16 | -0.13 |
| 2015 | 0.23 | 1.40 | 1.11 | 1.40 | 1.11 | 1.40 | 1.11 |
| 2016 | 0.42 | 0.89 | 0.60 | 0.89 | 0.60 | 0.89 | 0.60 |
| 2017 | 0.15 | -0.85 | -1.17 | -0.85 | -1.17 | -0.85 | -1.17 |
| 2018 | 0.48 | 1.70 | 1.38 | 1.70 | 1.38 | 1.70 | 1.38 |
| 2019 | -0.37 | -2.86 | -3.22 | -2.86 | -3.22 | -2.86 | -3.22 |
| 2020 | 0.02 | -1.07 | -1.33 | -1.07 | -1.33 | -1.07 | -1.33 |
| 2021 | 0.91 | 2.09 | 1.84 | 2.09 | 1.84 | 2.09 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -294% of the gross P&L (13% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.92% against 0.50%).
- Against the market: long side 0.61% a year (Sharpe 0.20), short side -0.11% (Sharpe -0.03; positive = its names lagged the market); long share 123%. Raw: long 8.49%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 234% | 1.16% | 0.54 | 0.57 |
| mid | -73% | -0.36% | -0.17 | 0.39 |
| high | -60% | -0.30% | -0.34 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | -0.197% | -39.8% | 420 |
| REGI@2012-01-19 | REGI | 0.166% | 33.4% | 1317 |
| FLGT@2016-09-29 | FLGT | 0.138% | 27.8% | 441 |
| STMP@2004-01-02 | STMP | 0.136% | 27.5% | 1673 |
| ICPT@2012-10-11 | ICPT | -0.122% | -24.7% | 530 |
| CORT@2004-04-14 | CORT | 0.120% | 24.3% | 1176 |
| WKHS@2016-01-07 | WKHS | -0.113% | -22.7% | 372 |
| PTC@2004-01-02 | PAR | -0.111% | -22.5% | 441 |
| CSOD@2011-03-17 | CSOD | -0.099% | -20.0% | 1943 |
| TMHC@2013-04-10 | TMHC | -0.096% | -19.3% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00352 | 281.1% | -0.9905% | -20.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00226 | 295.4% | -0.6686% | -13.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00326 | 171.6% | -0.5586% | -11.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00959 | -57.4% | -0.5503% | -11.1% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.01119 | -48.6% | -0.5439% | -11.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00771 | 66.2% | 0.5101% | 10.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00737 | -68.0% | -0.5010% | -10.1% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.00985 | 46.8% | 0.4611% | 9.3% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00760 | 58.5% | 0.4442% | 9.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00480 | 91.1% | 0.4376% | 8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.23 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **88,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
