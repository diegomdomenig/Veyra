# r2_fq46_intangible_adj_bp__paper

As the main score with 100% of SG&A capitalised (variant b, the paper's version: SG&A + R&D at 20% a year).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 179% / 12% / -57% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.58 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0033 / -2.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.30 |
| residual Sharpe after momentum and reversal | 0.59 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.28 |
| rank IC x 100 | -0.34 | -0.48 |
| IC t-stat | -2.58 | -2.76 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.92 |
| Sharpe, gross, best-net half-life | 0.19 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.12 |
| best-net half-life | 0 | 0 |
| style R² | 0.76 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.59** | -0.38 | 0.05 | 0.53 |
| unsmoothed (h0) | 0.19 | 0.59 | -0.38 | 0.05 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.17 | -0.27 | -0.02 | 0.06 | -0.07 | -0.68 | -0.06 | -0.51 | -0.06 | 0.41 | 0.60 | 0.40 | 0.38 | -0.36 | 0.76 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.19 | -0.21% | 0.42% | 3.3% |
| 2 | -0.10 | 0.12 | -0.24% | 0.29% | 2.3% |
| 5 | -0.15 | 0.07 | -0.35% | 0.27% | 2.1% |
| 10 | -0.18 | 0.03 | -0.43% | 0.26% | 2.0% |
| 20 | -0.21 | -0.00 | -0.51% | 0.25% | 2.0% |
| 40 | -0.24 | -0.02 | -0.55% | 0.24% | 1.9% |
| 60 | -0.24 | -0.03 | -0.56% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.34 | -0.35 | -0.36 | -0.36 | -0.37 | -0.37 | -0.37 | -0.38 | -0.37 | -0.37 | -0.38 | -0.38 | -0.38 | -0.38 | -0.38 | -0.39 | -0.39 | -0.40 | -0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.81 | 0.46 | 0.81 | 0.46 | 0.81 | 0.46 |
| 2013 | 0.09 | 1.16 | 0.71 | 1.16 | 0.71 | 1.16 | 0.71 |
| 2014 | -0.15 | 0.18 | -0.19 | 0.18 | -0.19 | 0.18 | -0.19 |
| 2015 | -1.09 | -0.99 | -1.22 | -0.99 | -1.22 | -0.99 | -1.22 |
| 2016 | 0.61 | 2.18 | 1.89 | 2.18 | 1.89 | 2.18 | 1.89 |
| 2017 | -0.82 | -2.20 | -2.57 | -2.20 | -2.57 | -2.20 | -2.57 |
| 2018 | -0.68 | -0.59 | -0.90 | -0.59 | -0.90 | -0.59 | -0.90 |
| 2019 | -0.78 | -0.20 | -0.45 | -0.20 | -0.45 | -0.20 | -0.45 |
| 2020 | -0.83 | -0.39 | -0.61 | -0.39 | -0.61 | -0.39 | -0.61 |
| 2021 | 0.33 | 2.05 | 1.80 | 2.05 | 1.80 | 2.05 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 179% of the gross P&L (12% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.46% against 0.46%).
- Against the market: long side 0.70% a year (Sharpe 0.38), short side -0.25% (Sharpe -0.22; positive = its names lagged the market); long share 154%. Raw: long 8.58%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 223% | 1.02% | 0.96 | 0.34 |
| mid | -136% | -0.62% | -0.47 | 0.33 |
| high | 13% | 0.06% | 0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.067% | -14.8% | 2517 |
| IMMU@2004-01-02 |  | -0.040% | -8.8% | 921 |
| STRP@2013-08-01 |  | -0.040% | -8.7% | 565 |
| BOOT@2014-10-30 | BOOT | -0.039% | -8.5% | 1471 |
| GME@2004-01-02 | GME | 0.039% | 8.5% | 2262 |
| UBNT@2011-10-14 | UI | -0.038% | -8.3% | 2307 |
| MOH@2004-01-02 | MOH | -0.037% | -8.2% | 2517 |
| W@2014-10-02 | W | -0.036% | -7.9% | 1574 |
| LNG@2004-01-02 | LNG | -0.036% | -7.9% | 2517 |
| MU@2004-01-02 | MU | 0.036% | 7.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2452% | -5.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1631% | -3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1586% | 3.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00113 | 140.1% | -0.1579% | -3.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00097 | 145.0% | -0.1413% | -3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1379% | -3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00117 | 114.4% | -0.1340% | -2.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00144 | -87.3% | 0.1256% | 2.8% | yes |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00158 | 76.6% | -0.1207% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00061 | 193.5% | 0.1185% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.33 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **47,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
