# r2_ow80_activist_sub5__a2_rise

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, shares up >= 20%.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.08 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.05 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3362% / 34% / -507% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.74 |
| IC t-stat (Newey-West, 10 lags) | -2.50 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0042 / -1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.04 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | -0.14 | 0.00 |
| residual Sharpe after momentum and reversal | -0.08 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | 0.07 |
| rank IC x 100 | -0.38 | -0.14 |
| IC t-stat | -2.50 | -0.88 |
| P&L t-stat, gross, unsmoothed | -0.45 | 0.00 |
| Sharpe, gross, best-net half-life | -0.06 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.18 |
| best-net half-life | 20 | 10 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.06 | **-0.08** | -0.06 | 0.05 | 0.02 |
| unsmoothed (h0) | -0.14 | -0.18 | -0.04 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.01 | 0.02 | 0.06 | -0.08 | 0.19 | -0.12 | -0.08 | 0.01 | 0.03 | -0.06 | 0.09 | -0.02 | 0.13 | 0.08 | 0.11 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.14 | -1.28% | 0.62% | 4.9% |
| 2 | -0.37 | -0.11 | -1.09% | 0.53% | 4.2% |
| 5 | -0.34 | -0.09 | -0.98% | 0.48% | 3.8% |
| 10 | -0.32 | -0.08 | -0.91% | 0.45% | 3.5% |
| 20 | -0.31 | -0.06 | -0.82% | 0.40% | 3.1% |
| 40 | -0.36 | -0.11 | -0.85% | 0.34% | 2.7% |
| 60 | -0.43 | -0.17 | -0.95% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.38 | -0.38 | -0.39 | -0.39 | -0.43 | -0.41 | -0.41 | -0.41 | -0.40 | -0.41 | -0.37 | -0.36 | -0.38 | -0.37 | -0.37 | -0.40 | -0.42 | -0.41 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.46 | 1.20 | 1.00 | 0.67 | 1.46 | 1.20 |
| 2013 | 0.02 | 1.91 | 1.62 | 2.13 | 1.77 | 1.91 | 1.62 |
| 2014 | -0.45 | 1.05 | 0.73 | -0.08 | -0.44 | 1.05 | 0.73 |
| 2015 | -0.62 | -1.05 | -1.31 | -0.68 | -1.00 | -1.05 | -1.31 |
| 2016 | -0.14 | -1.22 | -1.45 | -1.79 | -2.07 | -1.22 | -1.45 |
| 2017 | -0.32 | -0.66 | -0.94 | -0.30 | -0.63 | -0.66 | -0.94 |
| 2018 | -0.97 | -1.24 | -1.55 | -1.13 | -1.50 | -1.24 | -1.55 |
| 2019 | -0.14 | -0.07 | -0.32 | -0.11 | -0.42 | -0.07 | -0.32 |
| 2020 | -1.32 | -0.05 | -0.24 | -0.17 | -0.38 | -0.05 | -0.24 |
| 2021 | -0.24 | -0.22 | -0.43 | 0.11 | -0.15 | -0.22 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.06

- Top 1% of name-days: -3362% of the gross P&L (34% of the absolute contributions); top 10 names: -507%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.14% against -0.17%).
- Against the market: long side 0.57% a year (Sharpe 0.20), short side -0.69% (Sharpe -0.57; positive = its names lagged the market); long share -484%. Raw: long 8.38%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 711% | -1.21% | -0.62 | 0.24 |
| mid | -440% | 0.75% | 0.36 | 0.35 |
| high | -171% | 0.29% | 0.17 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.296% | -173.0% | 944 |
| STZ@2004-01-02 | STZ | 0.153% | -89.6% | 2517 |
| VVI@2004-01-02 | VVI | 0.153% | -89.3% | 2517 |
| VRX@2004-01-02 | BHC | -0.149% | 87.0% | 2517 |
| VG@2006-05-24 | VG | 0.117% | -68.4% | 1490 |
| BLUE@2013-06-19 | BLUE | -0.115% | 67.6% | 1868 |
| MAXR@2017-10-10 | MAXR | 0.108% | -63.3% | 756 |
| EXPE@2005-08-09 | EXPE | 0.104% | -60.7% | 2517 |
| SAIL@2017-11-17 | SAIL | 0.101% | -59.0% | 796 |
| WK@2014-12-12 | WK | 0.099% | -58.2% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-10 | CY@2004-01-02 | CY | 0.01520 | 48.9% | 0.7433% | -43.5% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.01893 | 37.2% | 0.7048% | -41.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00895 | 74.6% | 0.6675% | -39.1% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.01630 | 38.5% | 0.6279% | -36.8% |  |
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.01603 | 38.7% | 0.6208% | -36.4% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00856 | 69.2% | 0.5919% | -34.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00596 | 98.0% | 0.5840% | -34.2% |  |
| 2020-11-09 | VVI@2004-01-02 | VVI | 0.01550 | 37.4% | 0.5802% | -34.0% |  |
| 2021-02-16 | BLUE@2013-06-19 | BLUE | 0.01402 | -37.8% | -0.5306% | 31.1% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.01152 | -43.6% | -0.5025% | 29.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: -1553% of the gross P&L (40% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.31% against -0.41%).
- Against the market: long side 0.47% a year (Sharpe 0.15), short side -0.84% (Sharpe -0.65; positive = its names lagged the market); long share -127%. Raw: long 8.28%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 334% | -1.37% | -0.70 | 0.24 |
| mid | -149% | 0.61% | 0.27 | 0.35 |
| high | -85% | 0.35% | 0.17 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | 0.344% | -83.8% | 944 |
| VRX@2004-01-02 | BHC | -0.266% | 64.7% | 2517 |
| VG@2006-05-24 | VG | 0.179% | -43.5% | 1490 |
| IMMU@2004-01-02 |  | 0.163% | -39.6% | 926 |
| VVI@2004-01-02 | VVI | 0.154% | -37.5% | 2517 |
| STZ@2004-01-02 | STZ | 0.138% | -33.7% | 2517 |
| RETA@2016-05-26 | RETA | -0.135% | 32.8% | 838 |
| EBIX@2004-01-02 | EBIX | -0.116% | 28.2% | 2517 |
| KBR@2006-11-16 | KBR | 0.112% | -27.3% | 2517 |
| SEAS@2013-04-19 | SEAS | -0.108% | 26.2% | 1932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01619 | 98.0% | 1.5864% | -38.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01082 | 74.6% | 0.8069% | -19.7% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.01478 | 48.9% | 0.7228% | -17.6% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.01862 | 37.2% | 0.6935% | -16.9% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.01749 | 38.5% | 0.6739% | -16.4% |  |
| 2020-11-09 | VVI@2004-01-02 | VVI | 0.01642 | 37.4% | 0.6147% | -15.0% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.01497 | 40.9% | 0.6116% | -14.9% |  |
| 2021-12-09 | RETA@2016-05-26 | RETA | 0.01276 | -46.5% | -0.5933% | 14.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.01150 | -51.5% | -0.5919% | 14.4% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.01351 | -43.3% | -0.5849% | 14.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.26 | -0.68 |

## Trials

Trials in this window, every evaluation counted: **72,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
