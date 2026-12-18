# r2_in5_buy_breadth__seas_hist_w10

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; -SEAS(NB) where NB = 0, else 0 (windows ending 252, 504, 756 sessions before); W = 10 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.90 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.02 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 15% / -15% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.54 | 0.31 |
| residual Sharpe after momentum and reversal | 0.90 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.65 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.26 | 0.35 |
| P&L t-stat, gross, unsmoothed | 1.74 | 0.99 |
| Sharpe, gross, best-net half-life | 0.95 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.95 | **0.90** | 0.04 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.45 | 0.04 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.03 | 0.16 | 0.12 | -0.06 | -0.01 | 0.11 | 0.01 | 0.27 | -0.05 | -0.20 | -0.25 | -0.17 | -0.34 | 0.13 | 0.21 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.54 | -2.07% | 2.89% | 22.9% |
| 2 | -0.76 | 0.46 | -1.35% | 1.92% | 15.2% |
| 5 | -0.47 | 0.58 | -0.72% | 1.36% | 10.8% |
| 10 | -0.17 | 0.71 | -0.23% | 0.96% | 7.6% |
| 20 | 0.10 | 0.80 | 0.13% | 0.67% | 5.4% |
| 40 | 0.34 | 0.89 | 0.46% | 0.50% | 3.9% |
| 60 | 0.47 | 0.95 | 0.65% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.04 | 0.05 | -0.04 | -0.07 | -0.07 | -0.14 | -0.11 | -0.04 | 0.00 | -0.03 | 0.02 | -0.04 | -0.05 | -0.09 | -0.06 | -0.07 | -0.13 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | -0.23 | -0.86 | -0.43 | -2.47 | -0.23 | -0.86 |
| 2013 | 0.36 | -0.23 | -0.87 | -0.45 | -2.44 | -0.23 | -0.87 |
| 2014 | 0.24 | 1.80 | 1.23 | 0.26 | -1.49 | 1.80 | 1.23 |
| 2015 | -0.55 | 0.74 | 0.23 | 0.75 | -1.02 | 0.74 | 0.23 |
| 2016 | -0.10 | 1.01 | 0.49 | 0.75 | -0.75 | 1.01 | 0.49 |
| 2017 | 0.35 | 0.61 | 0.02 | 0.26 | -1.54 | 0.61 | 0.02 |
| 2018 | -0.15 | 2.23 | 1.72 | 0.34 | -1.29 | 2.23 | 1.72 |
| 2019 | -0.01 | 0.59 | 0.10 | 0.45 | -1.17 | 0.59 | 0.10 |
| 2020 | -0.37 | 2.28 | 1.91 | 2.90 | 1.66 | 2.28 | 1.91 |
| 2021 | 0.15 | 0.07 | -0.31 | -0.47 | -1.78 | 0.07 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.95

- Top 1% of name-days: -30% of the gross P&L (15% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.37% against 1.33%).
- Against the market: long side 0.68% a year (Sharpe 0.95), short side 0.65% (Sharpe 0.51; positive = its names lagged the market); long share 51%. Raw: long 8.55%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.41% | 0.45 | 0.36 |
| mid | 45% | 0.60% | 0.60 | 0.33 |
| high | 24% | 0.32% | 0.40 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.057% | -4.3% | 2517 |
| OPK@2007-06-13 | OPK | 0.056% | 4.2% | 1321 |
| NVAX@2004-01-02 | NVAX | -0.051% | -3.9% | 985 |
| ERI@2014-09-22 | CZR | -0.051% | -3.8% | 1177 |
| PAYC@2014-04-15 | PAYC | -0.049% | -3.7% | 1701 |
| BAS@2005-12-09 | BAS | 0.045% | 3.4% | 1383 |
| FFIN@2004-01-02 | FFIN | -0.045% | -3.4% | 2517 |
| EQT@2004-01-02 | EQT | -0.044% | -3.3% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.040% | -3.0% | 2517 |
| CHK@2004-01-02 | CHK | 0.040% | 3.0% | 1281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00168 | 193.5% | -0.3243% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00154 | 168.1% | -0.2593% | -2.0% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00402 | 61.5% | -0.2469% | -1.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00319 | 76.3% | -0.2439% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2339% | 1.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00316 | 68.6% | -0.2169% | -1.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00266 | -81.4% | 0.2163% | 1.6% | yes |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.00784 | 27.4% | -0.2147% | -1.6% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00339 | 58.6% | -0.1985% | -1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00212 | -87.3% | 0.1854% | 1.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -226% of the gross P&L (27% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.08% against 1.07%).
- Against the market: long side 0.61% a year (Sharpe 0.46), short side 0.46% (Sharpe 0.20; positive = its names lagged the market); long share 57%. Raw: long 8.47%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.33% | 0.24 | 0.35 |
| mid | 3% | 0.03% | 0.02 | 0.32 |
| high | 66% | 0.71% | 0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | -0.215% | -20.2% | 588 |
| GEB@2004-01-02 | INO | -0.104% | -9.8% | 1305 |
| SN@2011-12-14 | SN | -0.103% | -9.7% | 1116 |
| ZONA@2004-01-02 | RPRX | 0.094% | 8.8% | 674 |
| AXK@2004-01-02 | AXDX | 0.083% | 7.8% | 1302 |
| AMBC@2013-05-01 | AMBC | -0.081% | -7.6% | 1932 |
| WFT@2004-01-02 | WFT | 0.077% | 7.3% | 1321 |
| INSM@2004-01-02 | INSM | -0.077% | -7.2% | 2055 |
| TEX@2004-01-02 | TEX | -0.076% | -7.1% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.076% | -7.1% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01487 | 72.5% | -1.0782% | -10.1% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00903 | 69.6% | -0.6290% | -5.9% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.01536 | 40.8% | -0.6268% | -5.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00370 | 168.1% | -0.6224% | -5.8% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00843 | 61.5% | -0.5180% | -4.9% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00837 | -55.6% | 0.4649% | 4.4% |  |
| 2016-01-22 | RDYN@2006-06-28 | CSII | -0.01495 | -29.9% | 0.4464% | 4.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00226 | 193.5% | -0.4378% | -4.1% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | -0.00792 | -50.2% | 0.3976% | 3.7% |  |
| 2018-10-19 | OZRK@2004-01-02 | OZK | -0.01484 | -26.8% | 0.3974% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.01 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **32,790**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
