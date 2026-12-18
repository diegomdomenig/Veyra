# r2_nw4_overnight_news_gap_drift__neg_h5

As __neg_h10 held 5 sessions (short hold).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.34 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.27 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -349% / 30% / 85% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0145 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / 0.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.36 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.16 | 0.17 |
| residual Sharpe after momentum and reversal | 0.34 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.38 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 0.33 | 0.40 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.55 |
| Sharpe, gross, best-net half-life | 0.26 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.26 | **0.34** | -0.02 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.16 | 0.36 | -0.01 | -0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.02 | 0.05 | -0.06 | -0.08 | -0.04 | 0.08 | -0.06 | -0.00 | 0.05 | 0.03 | 0.06 | 0.03 | -0.04 | 0.03 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.16 | -0.45% | 0.58% | 4.6% |
| 2 | -0.46 | -0.04 | -0.49% | 0.42% | 3.3% |
| 5 | -0.23 | 0.12 | -0.29% | 0.40% | 3.2% |
| 10 | -0.25 | 0.07 | -0.34% | 0.38% | 3.0% |
| 20 | -0.46 | -0.23 | -0.98% | 0.38% | 3.0% |
| 40 | -0.03 | 0.26 | -0.06% | 0.37% | 2.9% |
| 60 | -0.09 | 0.21 | -0.15% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 1.17 | 0.69 | 0.39 | 0.26 | -0.42 | -1.45 | -0.42 | -1.17 | -1.25 | -0.76 | 0.57 | 0.31 | -1.11 | -0.04 | 0.24 | -0.33 | 0.25 | 1.37 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | -0.19 | -0.55 | -0.55 | -2.27 | -0.19 | -0.55 |
| 2013 | -0.21 | -1.16 | -1.52 | 0.65 | -0.09 | -1.16 | -1.52 |
| 2014 | 1.97 | -0.85 | -1.28 | -1.10 | -2.25 | -0.85 | -1.28 |
| 2015 | -1.06 | 0.44 | 0.11 | -0.04 | -0.66 | 0.44 | 0.11 |
| 2016 | -1.80 | 1.91 | 1.63 | 1.12 | 0.19 | 1.91 | 1.63 |
| 2017 | 2.85 | 2.94 | 2.61 | -1.32 | -2.32 | 2.94 | 2.61 |
| 2018 | 1.11 | -0.12 | -0.34 | -0.06 | -0.84 | -0.12 | -0.34 |
| 2019 | -0.90 | -0.48 | -0.72 | 0.23 | -0.37 | -0.48 | -0.72 |
| 2020 | 3.37 | 0.43 | 0.11 | 0.23 | -0.19 | 0.43 | 0.11 |
| 2021 | -16.44 | 0.25 | 0.03 | 1.66 | 1.28 | 0.25 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.26

- Top 1% of name-days: -349% of the gross P&L (30% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.47% against 0.47%).
- Against the market: long side -0.19% a year (Sharpe -0.18), short side 0.68% (Sharpe 0.31; positive = its names lagged the market); long share -39%. Raw: long 4.55%, short -4.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -79% | -0.37% | -0.32 | 0.16 |
| mid | 31% | 0.14% | 0.11 | 0.21 |
| high | 148% | 0.70% | 0.65 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.149% | -31.7% | 906 |
| BOOT@2014-10-30 | BOOT | 0.149% | 31.7% | 744 |
| SIX@2010-06-21 | SIX | 0.122% | 26.0% | 1631 |
| CDLX@2018-02-09 | CDLX | -0.121% | -25.7% | 317 |
| PRTA@2012-12-21 | PRTA | 0.108% | 23.0% | 1213 |
| KSS@2004-01-02 | KSS | 0.105% | 22.3% | 1631 |
| BTU@2017-04-04 | BTU | 0.096% | 20.4% | 307 |
| TLYS@2012-05-04 | TLYS | 0.086% | 18.2% | 307 |
| AXON@2015-06-11 | AXON | 0.081% | 17.2% | 84 |
| AVXS@2016-02-11 | AVXS | -0.076% | -16.1% | 150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00530 | 193.5% | -1.0254% | -21.9% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00860 | 81.6% | -0.7018% | -15.0% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.01629 | 42.9% | -0.6986% | -14.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00868 | 74.6% | -0.6472% | -13.8% |  |
| 2018-12-20 | SPPI@2004-01-02 | SPPI | -0.01558 | -38.8% | 0.6042% | 12.9% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00852 | -68.8% | 0.5858% | 12.5% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.01545 | 34.5% | -0.5323% | -11.3% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | -0.00924 | -56.4% | 0.5210% | 11.1% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00913 | 56.9% | -0.5193% | -11.1% |  |
| 2012-06-15 | ATPG@2004-01-02 | ATPG | -0.01607 | 29.8% | -0.4784% | -10.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -537% of the gross P&L (44% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.11% against 0.14%).
- Against the market: long side -0.18% a year (Sharpe -0.38), short side 0.32% (Sharpe 0.28; positive = its names lagged the market); long share -125%. Raw: long 0.98%, short -0.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.03% | -0.07 | 0.01 |
| mid | 95% | 0.13% | 0.20 | 0.02 |
| high | 29% | 0.04% | 0.07 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AER@2006-11-21 | AER | 0.078% | 55.4% | 129 |
| HZNP@2011-07-28 | HZNP | 0.071% | 50.5% | 95 |
| VVI@2004-01-02 | VVI | 0.059% | 41.6% | 129 |
| EAT@2004-01-02 | EAT | -0.058% | -40.9% | 129 |
| ATH@2016-12-09 | ATH | -0.052% | -36.9% | 41 |
| FXCM@2010-12-02 | FXCM | -0.051% | -36.2% | 30 |
| BA@2004-01-02 | BA | -0.051% | -36.1% | 129 |
| CCL@2004-01-02 | CCL | 0.047% | 33.5% | 129 |
| VAC@2011-11-22 | VAC | -0.045% | -31.8% | 119 |
| SCVL@2004-01-02 | SCVL | -0.044% | -31.1% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | AL@2011-04-19 | AL | -0.01096 | 45.4% | -0.4971% | -35.2% |  |
| 2020-03-12 | AER@2006-11-21 | AER | -0.01423 | -32.9% | 0.4688% | 33.2% |  |
| 2020-03-19 | AL@2011-04-19 | AL | -0.01225 | 38.0% | -0.4657% | -33.0% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.01400 | 33.0% | -0.4626% | -32.8% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.01353 | -33.4% | 0.4527% | 32.1% |  |
| 2020-03-18 | AL@2011-04-19 | AL | -0.01428 | -31.0% | 0.4430% | 31.4% |  |
| 2020-04-01 | CCL@2004-01-02 | CCL | -0.01268 | -33.2% | 0.4209% | 29.8% |  |
| 2020-03-19 | OKE@2004-01-02 | OKE | -0.01205 | 33.3% | -0.4013% | -28.4% |  |
| 2020-03-18 | OKE@2004-01-02 | OKE | -0.01405 | -28.5% | 0.4000% | 28.3% |  |
| 2020-03-18 | BKU@2011-01-28 | BKU | -0.01413 | -27.2% | 0.3847% | 27.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | 1.14 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **43,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
