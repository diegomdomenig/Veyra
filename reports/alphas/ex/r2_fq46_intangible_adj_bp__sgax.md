# r2_fq46_intangible_adj_bp__sgax

As the main score with an implied SG&A (gross profit - operating income - R&D) for quarters without the SG&A tag.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 12% / -31% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -2.68 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.40 |
| residual Sharpe after momentum and reversal | 0.85 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.35 |
| rank IC x 100 | -0.32 | -0.51 |
| IC t-stat | -2.68 | -3.00 |
| P&L t-stat, gross, unsmoothed | 1.17 | 1.22 |
| Sharpe, gross, best-net half-life | 0.41 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.68 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.85** | -0.33 | 0.06 | 0.50 |
| unsmoothed (h0) | 0.41 | 0.85 | -0.33 | 0.06 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.19 | -0.17 | -0.03 | 0.09 | -0.03 | -0.66 | -0.09 | -0.45 | -0.11 | 0.34 | 0.57 | 0.30 | 0.24 | -0.30 | 0.68 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.41 | 0.20% | 0.42% | 3.3% |
| 2 | 0.07 | 0.32 | 0.14% | 0.29% | 2.3% |
| 5 | 0.02 | 0.27 | 0.04% | 0.27% | 2.1% |
| 10 | -0.01 | 0.23 | -0.03% | 0.26% | 2.0% |
| 20 | -0.05 | 0.19 | -0.10% | 0.25% | 2.0% |
| 40 | -0.06 | 0.18 | -0.12% | 0.24% | 1.9% |
| 60 | -0.07 | 0.17 | -0.14% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.32 | -0.33 | -0.34 | -0.35 | -0.35 | -0.35 | -0.36 | -0.35 | -0.35 | -0.35 | -0.35 | -0.36 | -0.36 | -0.36 | -0.37 | -0.37 | -0.37 | -0.38 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.56 | 0.22 | 0.56 | 0.22 | 0.56 | 0.22 |
| 2013 | -0.22 | 0.28 | -0.13 | 0.28 | -0.13 | 0.28 | -0.13 |
| 2014 | 0.02 | 0.51 | 0.10 | 0.51 | 0.10 | 0.51 | 0.10 |
| 2015 | -1.03 | -0.70 | -0.97 | -0.70 | -0.97 | -0.70 | -0.97 |
| 2016 | 0.47 | 2.03 | 1.68 | 2.03 | 1.68 | 2.03 | 1.68 |
| 2017 | -0.68 | -1.34 | -1.77 | -1.34 | -1.77 | -1.34 | -1.77 |
| 2018 | -0.27 | 0.19 | -0.20 | 0.19 | -0.20 | 0.19 | -0.20 |
| 2019 | -0.77 | -0.22 | -0.52 | -0.22 | -0.52 | -0.22 | -0.52 |
| 2020 | -0.60 | 0.54 | 0.29 | 0.54 | 0.29 | 0.54 | 0.29 |
| 2021 | 0.11 | 1.82 | 1.52 | 1.82 | 1.52 | 1.82 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 101% of the gross P&L (12% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.83% against 0.86%).
- Against the market: long side 0.76% a year (Sharpe 0.43), short side 0.10% (Sharpe 0.10; positive = its names lagged the market); long share 88%. Raw: long 8.64%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 138% | 1.19% | 1.13 | 0.34 |
| mid | -49% | -0.42% | -0.32 | 0.33 |
| high | 11% | 0.09% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.072% | -8.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.050% | -5.8% | 1471 |
| MU@2004-01-02 | MU | 0.042% | 4.8% | 2517 |
| NAV@2004-01-02 |  | -0.040% | -4.6% | 2391 |
| LNG@2004-01-02 | LNG | -0.039% | -4.6% | 2517 |
| STRP@2013-08-01 |  | -0.039% | -4.5% | 565 |
| UBNT@2011-10-14 | UI | -0.039% | -4.5% | 2307 |
| BAC@2004-01-02 | BAC | 0.038% | 4.3% | 2517 |
| RH@2012-11-02 | RH | -0.036% | -4.2% | 2055 |
| IMMU@2004-01-02 |  | -0.036% | -4.2% | 921 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2454% | -2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00125 | 140.1% | -0.1753% | -2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1632% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1588% | 1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00129 | 114.4% | -0.1472% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1468% | 1.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00166 | -87.3% | 0.1453% | 1.7% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1397% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1237% | -1.4% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00169 | 70.5% | -0.1191% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.27 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **47,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
