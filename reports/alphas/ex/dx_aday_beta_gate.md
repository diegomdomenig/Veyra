# dx_aday_beta_gate

Announcement-day beta: 252-session market beta at the close before a FOMC statement, employment, CPI or PPI release session, zero otherwise (industry-neutral only) [w=252, rank].

Family D, catalogue idea R5; neutralisation: industry; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 160% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0034 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.51% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.84% |
| beta to the equal-weighted market | 0.26 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.18** | -0.41 | 0.35 | 0.22 |
| unsmoothed (h0) | 0.24 | 0.22 | -0.10 | 0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.80 | 0.92 | 0.28 | -0.29 | 0.12 | 0.20 | -0.14 | -0.30 | -0.06 | -0.37 | 0.06 | 0.19 | -0.04 | 0.05 | -0.10 | 0.92 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.24 | -2.72% | 3.40% | 27.0% |
| 2 | 0.15 | 0.24 | 1.12% | 0.34% | 2.7% |
| 5 | 0.17 | 0.25 | 1.20% | 0.33% | 2.6% |
| 10 | 0.18 | 0.26 | 1.29% | 0.32% | 2.6% |
| 20 | 0.19 | 0.27 | 1.34% | 0.31% | 2.5% |
| 40 | 0.21 | 0.30 | 1.43% | 0.31% | 2.4% |
| 60 | 0.23 | 0.31 | 1.51% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | -0.41 | -0.61 | -0.46 | -1.73 | -0.42 | -1.59 | -0.43 | -0.78 | 0.10 | -1.37 | -0.29 | 0.33 | -0.53 | -1.38 | -1.04 | -0.90 | 0.75 | 0.14 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.85 | 0.71 | 0.61 | 1.23 | -0.02 | 0.71 | 0.61 |
| 2013 | 1.71 | 1.15 | 1.02 | 1.25 | -0.64 | 1.15 | 1.02 |
| 2014 | 3.06 | -0.36 | -0.46 | 1.74 | 0.21 | -0.36 | -0.46 |
| 2015 | -0.91 | -1.05 | -1.16 | 0.17 | -1.30 | -1.05 | -1.16 |
| 2016 | 2.26 | 0.25 | 0.18 | 0.65 | -0.54 | 0.25 | 0.18 |
| 2017 | -0.73 | 0.68 | 0.56 | 0.03 | -1.87 | 0.68 | 0.56 |
| 2018 | -2.02 | -0.67 | -0.77 | -0.72 | -1.97 | -0.67 | -0.77 |
| 2019 | 3.53 | 0.37 | 0.29 | 1.45 | 0.12 | 0.37 | 0.29 |
| 2020 | -1.66 | 1.37 | 1.31 | -0.33 | -0.88 | 1.37 | 1.31 |
| 2021 | -4.57 | 0.11 | 0.04 | -1.44 | -2.51 | 0.11 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: 160% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.81% against 2.06%).
- Against the market: long side 1.21% a year (Sharpe 0.34), short side 0.84% (Sharpe 0.27; positive = its names lagged the market); long share 59%. Raw: long 9.08%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.69% | 0.56 | 0.32 |
| mid | 72% | 1.48% | 0.49 | 0.33 |
| high | -54% | -1.11% | -0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.056% | 2.7% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.051% | 2.5% | 2517 |
| CD@2004-01-02 | CAR | 0.049% | 2.4% | 2517 |
| STRP@2013-08-01 |  | 0.048% | 2.3% | 565 |
| LNG@2004-01-02 | LNG | 0.045% | 2.2% | 2517 |
| URI@2004-01-02 | URI | 0.042% | 2.1% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.040% | 1.9% | 903 |
| NXPI@2010-08-06 | NXPI | 0.039% | 1.9% | 2517 |
| HEES@2006-01-31 | HEES | 0.039% | 1.9% | 2412 |
| NVAX@2004-01-02 | NVAX | -0.038% | -1.9% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2802% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00114 | 170.8% | 0.1949% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00119 | 151.2% | 0.1800% | 0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00176 | 87.3% | -0.1535% | -0.7% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00220 | 66.2% | 0.1453% | 0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00122 | 98.0% | 0.1197% | 0.6% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00309 | 37.8% | 0.1167% | 0.6% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00281 | 41.2% | -0.1157% | -0.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00175 | -62.9% | 0.1099% | 0.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00098 | 108.3% | 0.1061% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 15% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.74% against 0.72%).
- Against the market: long side 0.46% a year (Sharpe 0.28), short side 0.26% (Sharpe 0.18; positive = its names lagged the market); long share 64%. Raw: long 1.79%, short -1.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.53% | 0.41 | 0.06 |
| mid | 49% | 0.36% | 0.26 | 0.06 |
| high | -23% | -0.17% | -0.23 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.021% | -2.9% | 438 |
| AVAN@2008-04-07 | CLDX | 0.016% | 2.2% | 161 |
| XON@2013-08-08 | XON | 0.015% | 2.1% | 227 |
| AMED@2004-01-02 | AMED | 0.015% | 2.1% | 438 |
| MBI@2004-01-02 | MBI | 0.015% | 2.0% | 438 |
| BLUE@2013-06-19 | BLUE | 0.014% | 2.0% | 320 |
| SLCA@2012-02-01 | SLCA | 0.014% | 1.9% | 303 |
| CCw@2015-06-19 | CC | 0.014% | 1.9% | 241 |
| OCGN@2019-09-30 | OCGN | -0.014% | -1.9% | 36 |
| PANL@2004-01-02 | OLED | 0.014% | 1.9% | 438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00124 | 87.7% | 0.1089% | 1.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00167 | -54.7% | -0.0911% | -1.3% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | 0.00156 | 45.4% | 0.0709% | 1.0% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.00113 | 61.9% | 0.0702% | 1.0% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00133 | 50.9% | 0.0677% | 0.9% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00118 | -57.0% | -0.0671% | -0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00074 | -84.5% | -0.0625% | -0.9% | yes |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00115 | -54.0% | -0.0620% | -0.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00098 | 61.9% | 0.0606% | 0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00059 | 101.1% | -0.0596% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.77 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **64,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
