# r2_in50_vest_retention__mkt

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 30, H = 126; neutralised to market and style instead of industry.

Family IN, catalogue idea IN50; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.23** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.03 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.25 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 11% / 39% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0022 / -2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.90.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.23 | -0.13 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.25 | -0.15 |
| residual Sharpe after momentum and reversal | 0.03 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.17 |
| rank IC x 100 | -0.18 | -0.21 |
| IC t-stat | -2.21 | -2.25 |
| P&L t-stat, gross, unsmoothed | -0.83 | -0.52 |
| Sharpe, gross, best-net half-life | -0.24 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.47 |
| best-net half-life | 20 | 20 |
| style R² | 0.28 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.23 | **0.03** | -0.14 | -0.00 | 0.29 |
| unsmoothed (h0) | -0.25 | 0.01 | -0.14 | -0.01 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.02 | -0.11 | -0.02 | 0.07 | 0.06 | -0.49 | 0.00 | -0.17 | -0.15 | 0.19 | 0.14 | 0.16 | 0.10 | -0.15 | 0.28 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.25 | -1.13% | 0.50% | 4.0% |
| 2 | -0.72 | -0.26 | -1.08% | 0.44% | 3.5% |
| 5 | -0.68 | -0.24 | -1.03% | 0.42% | 3.3% |
| 10 | -0.66 | -0.23 | -1.00% | 0.40% | 3.1% |
| 20 | -0.65 | -0.24 | -0.97% | 0.37% | 2.9% |
| 40 | -0.84 | -0.44 | -1.22% | 0.33% | 2.6% |
| 60 | -0.86 | -0.49 | -1.26% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.18 | -0.18 | -0.18 | -0.17 | -0.16 | -0.16 | -0.15 | -0.17 | -0.18 | -0.18 | -0.18 | -0.18 | -0.18 | -0.17 | -0.18 | -0.17 | -0.16 | -0.16 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | -0.92 | -1.38 | -0.49 | -1.03 | -1.15 | -1.60 |
| 2013 | -0.07 | 0.45 | -0.07 | 0.53 | -0.09 | 0.82 | 0.32 |
| 2014 | -0.19 | 1.06 | 0.51 | 0.86 | 0.20 | 1.04 | 0.56 |
| 2015 | 0.12 | 0.49 | -0.00 | 0.68 | 0.13 | 0.27 | -0.19 |
| 2016 | 0.24 | 1.34 | 0.89 | 0.99 | 0.45 | 1.22 | 0.77 |
| 2017 | -0.35 | -1.45 | -1.91 | -1.40 | -1.95 | -1.31 | -1.75 |
| 2018 | -0.46 | -0.94 | -1.39 | -0.94 | -1.45 | -0.78 | -1.21 |
| 2019 | -0.01 | 0.61 | 0.24 | 0.55 | 0.13 | 0.53 | 0.18 |
| 2020 | -0.47 | -0.78 | -1.13 | -1.06 | -1.44 | -0.91 | -1.27 |
| 2021 | -0.24 | -1.54 | -1.94 | -1.43 | -1.90 | -1.49 | -1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.23

- Top 1% of name-days: -38% of the gross P&L (11% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.37% against -0.35%).
- Against the market: long side 0.25% a year (Sharpe 0.20), short side -0.59% (Sharpe -0.47; positive = its names lagged the market); long share -74%. Raw: long 8.11%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | -0.29% | -0.42 | 0.23 |
| mid | -61% | 0.21% | 0.24 | 0.32 |
| high | 78% | -0.27% | -0.27 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.061% | 17.4% | 396 |
| WFR@2004-01-02 | SUNE | -0.053% | 15.2% | 482 |
| INFN@2007-06-07 | INFN | -0.049% | 14.1% | 1886 |
| TWP@2004-01-02 | TREX | -0.047% | 13.3% | 2517 |
| DAR@2004-01-02 | DAR | -0.043% | 12.3% | 2060 |
| EHTH@2006-10-13 | EHTH | -0.043% | 12.2% | 1661 |
| BBG@2004-12-10 | HPR | 0.042% | -11.9% | 1247 |
| BLDR@2005-06-22 | BLDR | 0.040% | -11.5% | 854 |
| BLMN@2012-08-08 | BLMN | 0.039% | -11.2% | 1411 |
| PNFP@2004-01-02 | PNFP | 0.039% | -11.2% | 2231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00223 | -89.9% | -0.2001% | 5.7% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00166 | -92.8% | 0.1543% | -4.4% | yes |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00182 | 82.2% | 0.1496% | -4.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00219 | -66.0% | 0.1447% | -4.1% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00214 | 65.0% | 0.1392% | -4.0% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00340 | 39.7% | -0.1350% | 3.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00162 | 74.6% | 0.1210% | -3.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00184 | -61.9% | -0.1139% | 3.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00194 | -55.0% | 0.1069% | -3.1% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00371 | -28.5% | -0.1058% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -23% of the gross P&L (11% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.41% against -0.38%).
- Against the market: long side 0.30% a year (Sharpe 0.24), short side -0.66% (Sharpe -0.50; positive = its names lagged the market); long share -84%. Raw: long 8.15%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 109% | -0.41% | -0.59 | 0.23 |
| mid | -44% | 0.17% | 0.19 | 0.32 |
| high | 35% | -0.13% | -0.13 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INFN@2007-06-07 | INFN | -0.052% | 13.9% | 1872 |
| DNDN@2004-01-02 | DNDN | -0.047% | 12.5% | 206 |
| TWP@2004-01-02 | TREX | -0.047% | 12.5% | 2511 |
| PNFP@2004-01-02 | PNFP | 0.046% | -12.3% | 2195 |
| UCTT@2004-03-25 | UCTT | -0.046% | 12.2% | 1196 |
| BLMN@2012-08-08 | BLMN | 0.045% | -11.9% | 1379 |
| SOLR@2008-07-24 |  | 0.042% | -11.2% | 506 |
| WFR@2004-01-02 | SUNE | -0.042% | 11.2% | 425 |
| BLDR@2005-06-22 | BLDR | 0.042% | -11.2% | 754 |
| EHTH@2006-10-13 | EHTH | -0.042% | 11.1% | 1621 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00223 | -89.9% | -0.2001% | 5.3% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00210 | -92.8% | 0.1948% | -5.2% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00246 | -66.0% | 0.1626% | -4.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00187 | 82.2% | 0.1535% | -4.1% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00225 | 65.0% | 0.1460% | -3.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00357 | 39.7% | -0.1421% | 3.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00260 | -51.9% | 0.1346% | -3.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00235 | -55.0% | 0.1292% | -3.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00163 | 74.6% | 0.1214% | -3.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00182 | -61.9% | -0.1127% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.16 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **83,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
