# r2_pm6_id_mom_term__skip5

T-stat of the industry-relative intraday return over t-252..t-6.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.88 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | -0.06 |
| residual Sharpe after momentum and reversal | 0.46 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.16 |
| rank IC x 100 | 0.63 | 0.78 |
| IC t-stat | 3.88 | 3.37 |
| P&L t-stat, gross, unsmoothed | 0.90 | -0.18 |
| Sharpe, gross, best-net half-life | 0.51 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.46** | 0.71 | -0.02 | 0.84 |
| unsmoothed (h0) | 0.28 | 0.08 | 0.74 | -0.12 | 0.85 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.08 | 0.04 | -0.04 | -0.11 | 0.87 | 0.02 | 0.41 | 0.18 | -0.36 | -0.38 | -0.23 | -0.29 | 0.25 | 0.84 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.28 | -0.39% | 1.17% | 9.3% |
| 2 | 0.07 | 0.30 | 0.27% | 0.57% | 4.5% |
| 5 | 0.15 | 0.33 | 0.54% | 0.42% | 3.4% |
| 10 | 0.20 | 0.37 | 0.74% | 0.36% | 2.8% |
| 20 | 0.25 | 0.41 | 0.91% | 0.32% | 2.5% |
| 40 | 0.31 | 0.46 | 1.09% | 0.29% | 2.3% |
| 60 | 0.35 | 0.51 | 1.23% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.64 | 0.64 | 0.65 | 0.65 | 0.66 | 0.67 | 0.69 | 0.69 | 0.68 | 0.68 | 0.69 | 0.69 | 0.70 | 0.70 | 0.72 | 0.72 | 0.72 | 0.73 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 1.18 | 0.97 | 0.57 | 0.08 | 1.18 | 0.97 |
| 2013 | 0.49 | 1.43 | 1.18 | 1.15 | 0.52 | 1.43 | 1.18 |
| 2014 | 0.39 | 0.79 | 0.52 | 0.90 | 0.24 | 0.79 | 0.52 |
| 2015 | 1.66 | 1.50 | 1.36 | 1.51 | 1.16 | 1.50 | 1.36 |
| 2016 | -0.13 | -0.58 | -0.75 | -0.69 | -1.22 | -0.58 | -0.75 |
| 2017 | 0.54 | 1.03 | 0.83 | 0.95 | 0.44 | 1.03 | 0.83 |
| 2018 | 1.54 | 1.38 | 1.22 | 1.66 | 1.25 | 1.38 | 1.22 |
| 2019 | -0.00 | -0.54 | -0.67 | -0.76 | -1.13 | -0.54 | -0.67 |
| 2020 | 0.64 | 0.13 | 0.02 | -0.56 | -0.79 | 0.13 | 0.02 |
| 2021 | 0.62 | 0.22 | 0.08 | -0.23 | -0.66 | 0.22 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -69% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.79% against 1.77%).
- Against the market: long side 0.84% a year (Sharpe 0.43), short side 0.92% (Sharpe 0.53; positive = its names lagged the market); long share 48%. Raw: long 8.70%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.69% | 0.59 | 0.33 |
| mid | 54% | 0.96% | 0.62 | 0.34 |
| high | 7% | 0.12% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.052% | -2.9% | 525 |
| ENPH@2012-03-30 | ENPH | 0.041% | 2.3% | 989 |
| CVNA@2017-04-28 | CVNA | 0.040% | 2.3% | 903 |
| AMC@2013-12-18 | AMC | -0.039% | -2.2% | 1491 |
| TGH@2007-10-10 | TGH | 0.038% | 2.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.035% | -2.0% | 985 |
| MOXC@2016-11-15 | MOXC | -0.032% | -1.8% | 85 |
| IMMU@2004-01-02 |  | 0.031% | 1.8% | 926 |
| EHTH@2006-10-13 | EHTH | 0.031% | 1.7% | 1824 |
| CDLX@2018-02-09 | CDLX | 0.030% | 1.7% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00116 | 230.9% | -0.2673% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00173 | 145.0% | 0.2509% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00138 | 171.6% | -0.2375% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00136 | 146.0% | -0.1991% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00195 | 95.2% | -0.1857% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00133 | 140.1% | 0.1857% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00060 | 281.1% | 0.1694% | 1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00212 | 74.3% | -0.1573% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00176 | 85.8% | -0.1507% | -0.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00198 | 69.2% | 0.1372% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -153% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.02% against 1.04%).
- Against the market: long side 0.47% a year (Sharpe 0.25), short side 0.54% (Sharpe 0.29; positive = its names lagged the market); long share 46%. Raw: long 8.34%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.43% | 0.35 | 0.33 |
| mid | 75% | 0.78% | 0.52 | 0.33 |
| high | -16% | -0.17% | -0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.042% | -4.1% | 525 |
| ENPH@2012-03-30 | ENPH | 0.034% | 3.2% | 989 |
| CAND@2004-01-02 | ICON | 0.034% | 3.2% | 1469 |
| CVNA@2017-04-28 | CVNA | 0.032% | 3.1% | 903 |
| TGH@2007-10-10 | TGH | 0.032% | 3.1% | 2517 |
| SCST@2004-01-02 | SAIA | 0.032% | 3.0% | 2517 |
| PCYC@2004-01-02 |  | 0.030% | 2.9% | 857 |
| GME@2004-01-02 | GME | -0.030% | -2.8% | 2285 |
| SAM@2004-01-02 | SAM | 0.029% | 2.8% | 2517 |
| MGG@2004-01-02 | MGM | -0.029% | -2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00164 | 171.6% | -0.2819% | -2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1704% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00114 | 146.0% | -0.1662% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00148 | 103.9% | -0.1540% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1446% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00051 | 281.1% | 0.1438% | 1.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00175 | 74.3% | -0.1303% | -1.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00152 | 83.0% | -0.1260% | -1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00136 | 91.1% | -0.1242% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00121 | 97.6% | -0.1181% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.67 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **5,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
