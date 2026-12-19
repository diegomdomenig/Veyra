# r2_fl91_declaration_delay__med

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the latest declaration + the firm's median gap between declarations; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.02 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.21 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -381% / 27% / -48% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0032 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.04 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | -0.00 | -0.09 |
| residual Sharpe after momentum and reversal | 0.02 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | -0.00 |
| rank IC x 100 | 0.38 | -0.27 |
| IC t-stat | 1.46 | -1.55 |
| P&L t-stat, gross, unsmoothed | -0.01 | -0.26 |
| Sharpe, gross, best-net half-life | 0.17 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.20 |
| best-net half-life | 60 | 20 |
| style R² | 0.38 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.21 | **0.02** | 0.18 | 0.01 | 0.21 |
| unsmoothed (h0) | -0.00 | 0.03 | 0.15 | -0.11 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.20 | 0.01 | -0.02 | 0.07 | 0.47 | -0.07 | 0.35 | 0.03 | -0.40 | -0.31 | -0.26 | -0.27 | 0.34 | 0.38 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.00 | -1.99% | 1.79% | 14.2% |
| 2 | -0.50 | 0.06 | -1.14% | 1.09% | 8.7% |
| 5 | -0.39 | 0.08 | -0.81% | 0.80% | 6.3% |
| 10 | -0.25 | 0.16 | -0.48% | 0.60% | 4.8% |
| 20 | -0.14 | 0.21 | -0.25% | 0.45% | 3.5% |
| 40 | -0.12 | 0.18 | -0.22% | 0.34% | 2.7% |
| 60 | -0.11 | 0.17 | -0.20% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.47 | 0.43 | 0.40 | 0.48 | 0.45 | 0.44 | 0.38 | 0.41 | 0.45 | 0.54 | 0.53 | 0.55 | 0.58 | 0.55 | 0.54 | 0.51 | 0.48 | 0.50 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.56 | 0.99 | 0.62 | -0.43 | -1.37 | 1.20 | 0.87 |
| 2015 | 0.98 | 1.39 | 0.93 | 1.85 | 0.72 | 1.01 | 0.64 |
| 2016 | 0.14 | -0.80 | -1.24 | -1.17 | -2.29 | -1.17 | -1.50 |
| 2017 | 0.70 | 0.19 | -0.28 | -0.62 | -1.73 | 0.34 | -0.06 |
| 2018 | -0.24 | -1.37 | -1.89 | -0.33 | -1.23 | -1.08 | -1.52 |
| 2019 | -0.28 | 0.48 | 0.01 | -0.27 | -1.35 | 0.56 | 0.15 |
| 2020 | 0.71 | 0.65 | 0.39 | 0.59 | 0.06 | 0.54 | 0.33 |
| 2021 | 0.50 | -0.07 | -0.49 | -0.00 | -1.11 | -0.29 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.21

- Top 1% of name-days: -381% of the gross P&L (27% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.38% against 0.38%).
- Against the market: long side 0.37% a year (Sharpe 0.23), short side -0.03% (Sharpe -0.01; positive = its names lagged the market); long share 109%. Raw: long 5.71%, short -5.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.17% | 0.18 | 0.20 |
| mid | 173% | 0.66% | 0.70 | 0.22 |
| high | -118% | -0.45% | -0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRR@2004-01-02 | CRR | 0.127% | 33.3% | 1135 |
| KEY@2004-01-02 | KEY | -0.117% | -30.7% | 1931 |
| GES@2004-01-02 | GES | -0.101% | -26.3% | 1931 |
| BA@2004-01-02 | BA | -0.088% | -23.0% | 1931 |
| DK@2006-05-04 | DK | -0.087% | -22.9% | 1931 |
| MUR@2004-01-02 | MUR | 0.084% | 21.8% | 1931 |
| QEPw@2010-06-16 | QEP | -0.070% | -18.4% | 1321 |
| NTLS@2006-02-09 | NTLS | 0.070% | 18.2% | 169 |
| SIG@2004-11-16 | SIG | 0.062% | 16.1% | 1931 |
| RAVN@2004-01-02 |  | -0.062% | -16.1% | 1910 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-05-07 | SXT@2004-01-02 | SXT | -0.19415 | 3.2% | -0.6173% | -16.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00444 | 124.5% | -0.5530% | -14.5% |  |
| 2019-08-06 | TEN@2004-01-02 | TEN | -0.02333 | 17.2% | -0.4022% | -10.5% |  |
| 2019-01-17 | SIG@2004-11-16 | SIG | -0.01545 | -24.7% | 0.3813% | 10.0% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.01072 | 35.3% | -0.3783% | -9.9% |  |
| 2014-05-08 | SXT@2004-01-02 | SXT | -0.16681 | -2.3% | 0.3775% | 9.9% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.00939 | -38.2% | 0.3584% | 9.4% |  |
| 2014-07-02 | PNM@2004-01-02 | PNM | -0.12820 | -2.8% | 0.3571% | 9.3% |  |
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.01437 | 24.7% | -0.3553% | -9.3% |  |
| 2014-09-16 | GRT@2004-01-02 | GRT | -0.01167 | 29.8% | -0.3483% | -9.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 61266% of the gross P&L (40% of the absolute contributions); top 10 names: 8874%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.10% against -0.00%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side -0.12% (Sharpe -0.04; positive = its names lagged the market); long share -19%. Raw: long 5.35%, short -5.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7861% | -0.37% | -0.24 | 0.20 |
| mid | -9721% | 0.46% | 0.30 | 0.22 |
| high | 1961% | -0.09% | -0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BA@2004-01-02 | BA | -0.167% | 3506.9% | 1931 |
| REVG@2017-01-27 | REVG | 0.165% | -3470.8% | 544 |
| KEY@2004-01-02 | KEY | -0.139% | 2922.6% | 1931 |
| MUR@2004-01-02 | MUR | 0.134% | -2808.6% | 1931 |
| ABM@2004-01-02 | ABM | -0.110% | 2318.8% | 1931 |
| SNX@2004-01-02 | SNX | -0.109% | 2292.1% | 1931 |
| AMGN@2004-01-02 | AMGN | -0.104% | 2186.2% | 1931 |
| GLT@2004-01-02 | GLT | 0.104% | -2184.3% | 1868 |
| PNM@2004-01-02 | PNM | -0.100% | 2100.3% | 1931 |
| QEPw@2010-06-16 | QEP | -0.096% | 2011.2% | 1321 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.01968 | 124.5% | -2.4501% | 5151.7% |  |
| 2018-12-20 | REVG@2017-01-27 | REVG | -0.05391 | -22.9% | 1.2326% | -2591.7% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.02001 | -38.2% | 0.7640% | -1606.5% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.01987 | -36.5% | 0.7258% | -1526.2% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.02023 | 35.3% | -0.7138% | 1500.9% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.01858 | -38.1% | 0.7076% | -1487.7% |  |
| 2018-12-19 | ABM@2004-01-02 | ABM | -0.04453 | 13.7% | -0.6122% | 1287.1% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.02120 | 25.4% | -0.5381% | 1131.3% |  |
| 2018-05-24 | UVV@2004-01-02 | UVV | -0.01752 | 29.7% | -0.5207% | 1094.9% |  |
| 2020-03-19 | GVA@2004-01-02 | GVA | -0.01908 | 27.1% | -0.5175% | 1088.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.11 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **75,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
