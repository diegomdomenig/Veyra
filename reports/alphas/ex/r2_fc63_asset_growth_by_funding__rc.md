# r2_fc63_asset_growth_by_funding__rc

Control: +rc alone (retained operating cash over AX[4]); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -182% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.78 |
| IC t-stat (Newey-West, 10 lags) | 5.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 5.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.20 |
| residual Sharpe after momentum and reversal | 0.41 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.31 |
| rank IC x 100 | 0.38 | 0.39 |
| IC t-stat | 5.41 | 4.63 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.59 |
| Sharpe, gross, best-net half-life | 0.39 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.28 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.41** | 0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.39 | 0.41 | 0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.16 | -0.31 | 0.06 | 0.02 | -0.21 | -0.02 | 0.02 | -0.09 | 0.22 | 0.01 | 0.02 | 0.43 | 0.10 | 0.00 | 0.28 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.39 | 0.21% | 0.47% | 3.8% |
| 2 | 0.02 | 0.29 | 0.04% | 0.40% | 3.2% |
| 5 | -0.03 | 0.23 | -0.07% | 0.38% | 3.0% |
| 10 | -0.06 | 0.20 | -0.13% | 0.36% | 2.8% |
| 20 | -0.04 | 0.21 | -0.10% | 0.33% | 2.6% |
| 40 | 0.01 | 0.26 | 0.03% | 0.31% | 2.4% |
| 60 | 0.05 | 0.28 | 0.11% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.37 | 0.35 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.31 | 0.30 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.40 | -0.90 | -0.40 | -0.90 | -0.40 | -0.90 |
| 2013 | 0.10 | 0.43 | 0.01 | 0.43 | 0.01 | 0.43 | 0.01 |
| 2014 | 0.30 | -0.73 | -1.02 | -0.73 | -1.02 | -0.73 | -1.02 |
| 2015 | 0.19 | 0.54 | 0.25 | 0.54 | 0.25 | 0.54 | 0.25 |
| 2016 | 0.47 | 1.87 | 1.55 | 1.87 | 1.55 | 1.87 | 1.55 |
| 2017 | 0.58 | 0.24 | -0.12 | 0.24 | -0.12 | 0.24 | -0.12 |
| 2018 | 0.87 | 1.33 | 1.02 | 1.33 | 1.02 | 1.33 | 1.02 |
| 2019 | -0.27 | -3.01 | -3.36 | -3.01 | -3.36 | -3.01 | -3.36 |
| 2020 | 0.23 | -0.61 | -0.86 | -0.61 | -0.86 | -0.61 | -0.86 |
| 2021 | 1.45 | 2.98 | 2.76 | 2.98 | 2.76 | 2.98 | 2.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: -182% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.19% against 0.94%).
- Against the market: long side 1.00% a year (Sharpe 0.42), short side -0.08% (Sharpe -0.03; positive = its names lagged the market); long share 109%. Raw: long 8.87%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 138% | 1.30% | 0.98 | 0.30 |
| mid | -27% | -0.25% | -0.17 | 0.36 |
| high | -12% | -0.11% | -0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | -0.090% | -9.6% | 2116 |
| ACAD@2004-05-27 | ACAD | -0.070% | -7.5% | 1287 |
| ABMD@2004-01-02 | ABMD | 0.069% | 7.4% | 2410 |
| MKTX@2004-11-05 | MKTX | 0.068% | 7.3% | 2170 |
| ENPH@2012-03-30 | ENPH | 0.067% | 7.1% | 989 |
| NKTR@2004-01-02 | NKTR | -0.065% | -7.0% | 733 |
| DXCM@2005-04-14 | DXCM | 0.065% | 7.0% | 2099 |
| SEDG@2015-03-26 | SEDG | 0.063% | 6.8% | 1421 |
| HTI@2004-11-01 | HALO | -0.063% | -6.7% | 1538 |
| RUN@2015-08-05 | RUN | -0.062% | -6.6% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00197 | 295.4% | -0.5821% | -6.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00204 | 281.1% | -0.5742% | -6.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00170 | 171.6% | -0.2924% | -3.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00254 | 97.6% | -0.2484% | -2.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00216 | 114.4% | 0.2466% | 2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00167 | 146.0% | 0.2445% | 2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00255 | -92.8% | 0.2361% | 2.5% | yes |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00335 | 66.3% | 0.2221% | 2.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00335 | 64.9% | 0.2173% | 2.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00188 | 112.2% | -0.2107% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.29 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **88,895**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
