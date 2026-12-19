# r2_nw73_stale_news_fade__fresh0

Post-hoc: +z[k] on events with ST0 <= 0.2, where an article without an earlier article within 30 days counts as fresh (ST 0).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.93 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.50 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 44% / 36% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.36 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.36 | 0.30 |
| residual Sharpe after momentum and reversal | 0.93 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.38 |
| rank IC x 100 | 0.04 | 0.01 |
| IC t-stat | 0.83 | 0.10 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.97 |
| Sharpe, gross, best-net half-life | 0.39 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.45 | **0.93** | 0.05 | -0.53 | 0.24 |
| unsmoothed (h0) | 0.36 | 0.79 | 0.02 | -0.70 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | 0.05 | 0.06 | -0.00 | -0.09 | 0.41 | 0.13 | 0.18 | 0.21 | -0.19 | -0.21 | -0.17 | -0.17 | 0.11 | 0.25 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | 0.36 | -8.00% | 9.82% | 77.9% |
| 2 | -0.76 | 0.45 | -3.08% | 4.67% | 37.0% |
| 5 | -0.60 | 0.39 | -1.79% | 2.71% | 21.5% |
| 10 | -0.52 | 0.30 | -1.23% | 1.69% | 13.4% |
| 20 | -0.35 | 0.31 | -0.69% | 1.06% | 8.4% |
| 40 | -0.19 | 0.33 | -0.36% | 0.73% | 5.8% |
| 60 | -0.08 | 0.39 | -0.14% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.02 | 0.01 | 0.02 | -0.03 | -0.03 | -0.02 | 0.02 | -0.02 | 0.02 | 0.00 | 0.05 | -0.02 | -0.03 | -0.03 | 0.01 | -0.03 | -0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.81 | 0.00 | 1.37 | -1.02 | 0.02 | -0.55 |
| 2013 | 0.02 | 0.57 | -1.17 | 0.23 | -2.30 | 1.95 | 1.39 |
| 2014 | 0.01 | 0.81 | -0.91 | 1.87 | -0.73 | 0.64 | 0.06 |
| 2015 | 0.12 | -0.32 | -1.71 | -0.36 | -2.53 | 1.10 | 0.62 |
| 2016 | -0.03 | 0.23 | -1.19 | -0.35 | -2.49 | -1.90 | -2.50 |
| 2017 | -0.10 | 0.34 | -1.24 | -0.03 | -2.22 | 1.68 | 1.20 |
| 2018 | -0.04 | 0.01 | -1.41 | 0.25 | -1.89 | 0.23 | -0.26 |
| 2019 | 0.09 | 0.48 | -0.76 | 0.80 | -0.94 | 0.04 | -0.44 |
| 2020 | 0.19 | 0.14 | -0.55 | -0.35 | -1.26 | -0.95 | -1.31 |
| 2021 | -0.02 | 1.14 | 0.19 | 1.33 | -0.25 | 1.67 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.45

- Top 1% of name-days: 87% of the gross P&L (44% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.90% against 1.84%).
- Against the market: long side 1.15% a year (Sharpe 0.37), short side 0.69% (Sharpe 0.21; positive = its names lagged the market); long share 62%. Raw: long 9.01%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.57% | 0.27 | 0.23 |
| mid | 71% | 1.30% | 0.50 | 0.30 |
| high | -1% | -0.03% | -0.01 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.265% | 14.4% | 753 |
| CYRX@2015-07-24 | CYRX | 0.174% | 9.5% | 586 |
| AIMT@2015-08-06 |  | -0.156% | -8.5% | 766 |
| PLUG@2004-01-02 | PLUG | 0.147% | 8.0% | 422 |
| TSRO@2012-06-28 |  | 0.138% | 7.5% | 1284 |
| CCXI@2012-02-08 | CCXI | -0.133% | -7.2% | 409 |
| INFN@2007-06-07 | INFN | -0.129% | -7.0% | 1836 |
| ALNY@2004-05-28 | ALNY | 0.125% | 6.8% | 2517 |
| AER@2006-11-21 | AER | 0.125% | 6.8% | 2517 |
| GM@2010-11-18 | GM | 0.112% | 6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00860 | 171.6% | -1.4755% | -8.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01278 | 96.0% | -1.2261% | -6.7% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.03784 | 27.9% | 1.0573% | 5.8% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01410 | 68.1% | 0.9593% | 5.2% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01682 | 57.0% | 0.9587% | 5.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00772 | 121.7% | 0.9391% | 5.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00799 | 99.8% | -0.7971% | -4.3% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.02121 | 37.3% | -0.7920% | -4.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.01082 | 71.9% | -0.7785% | -4.2% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.02444 | 30.5% | 0.7462% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 93% of the gross P&L (16% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.48% against 2.07%).
- Against the market: long side 1.27% a year (Sharpe 0.31), short side 0.81% (Sharpe 0.18; positive = its names lagged the market); long share 61%. Raw: long 9.15%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.16% | -0.05 | 0.22 |
| mid | 88% | 1.82% | 0.47 | 0.29 |
| high | 20% | 0.41% | 0.13 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.476% | -23.0% | 41 |
| RETA@2016-05-26 | RETA | 0.403% | 19.5% | 51 |
| CYRX@2015-07-24 | CYRX | 0.290% | 14.0% | 49 |
| ALNY@2004-05-28 | ALNY | 0.209% | 10.1% | 294 |
| FB@2012-05-18 | FB | -0.197% | -9.5% | 1149 |
| AVII@2004-01-02 | SRPT | 0.194% | 9.4% | 256 |
| AER@2006-11-21 | AER | 0.181% | 8.8% | 157 |
| PLUG@2004-01-02 | PLUG | 0.179% | 8.6% | 75 |
| IMMU@2004-01-02 | IMMU | -0.178% | -8.6% | 111 |
| F@2004-01-02 | F | -0.171% | -8.3% | 950 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.02702 | 171.6% | -4.6359% | -22.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01769 | 99.8% | -1.7649% | -8.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02922 | 57.0% | 1.6656% | 8.1% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02407 | 68.1% | 1.6383% | 7.9% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.04079 | -38.4% | -1.5659% | -7.6% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.05399 | 27.9% | 1.5087% | 7.3% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | 0.03612 | -35.8% | -1.2938% | -6.3% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.03097 | -40.1% | 1.2425% | 6.0% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.02514 | 48.9% | -1.2290% | -5.9% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02122 | 57.0% | -1.2092% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.10 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **84,135**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
