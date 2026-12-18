# r2_ow1_skill_trade_follow__tb_l10

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, L = 10.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.31 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.27 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 19% / 55% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.11 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.29 | 0.09 |
| residual Sharpe after momentum and reversal | 0.31 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.06 |
| rank IC x 100 | 0.08 | 0.04 |
| IC t-stat | 1.60 | 0.71 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.29 |
| Sharpe, gross, best-net half-life | 0.31 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.43 |
| best-net half-life | 2 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.31 | **0.31** | 0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.29 | 0.30 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | -0.02 | 0.04 | -0.00 | 0.02 | 0.01 | 0.03 | -0.02 | -0.02 | 0.01 | 0.01 | 0.03 | 0.03 | -0.07 | 0.02 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.29 | -0.67% | 0.88% | 7.0% |
| 2 | -0.29 | 0.31 | -0.45% | 0.67% | 5.3% |
| 5 | -0.29 | 0.24 | -0.45% | 0.58% | 4.6% |
| 10 | -0.37 | 0.13 | -0.57% | 0.52% | 4.1% |
| 20 | -0.46 | 0.00 | -0.71% | 0.46% | 3.6% |
| 40 | -0.45 | -0.03 | -0.71% | 0.41% | 3.2% |
| 60 | -0.41 | -0.02 | -0.66% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.08 | 0.09 | 0.08 | 0.08 | 0.11 | 0.11 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.08 | 0.08 | 0.05 | 0.05 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.06 | -0.80 | -0.12 | -1.03 | -0.06 | -0.80 |
| 2013 | -0.07 | 1.77 | 1.08 | 1.71 | 0.84 | 1.77 | 1.08 |
| 2014 | 0.25 | 1.88 | 1.20 | 1.89 | 1.06 | 1.88 | 1.20 |
| 2015 | 0.26 | -1.05 | -1.65 | -1.23 | -1.97 | -1.05 | -1.65 |
| 2016 | 0.05 | -0.82 | -1.42 | -0.74 | -1.47 | -0.82 | -1.42 |
| 2017 | -0.21 | -1.96 | -2.56 | -1.96 | -2.67 | -1.96 | -2.56 |
| 2018 | -0.02 | 1.22 | 0.55 | 1.11 | 0.31 | 1.22 | 0.55 |
| 2019 | 0.14 | 0.28 | -0.24 | 0.40 | -0.23 | 0.28 | -0.24 |
| 2020 | 0.15 | 1.24 | 0.72 | 1.30 | 0.66 | 1.24 | 0.72 |
| 2021 | 0.36 | 0.59 | 0.09 | 0.58 | -0.03 | 0.59 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.31

- Top 1% of name-days: 27% of the gross P&L (19% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.40% against 0.48%).
- Against the market: long side 0.22% a year (Sharpe 0.13), short side 0.22% (Sharpe 0.13; positive = its names lagged the market); long share 49%. Raw: long 8.08%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -100% | -0.48% | -0.45 | 0.34 |
| mid | 141% | 0.67% | 0.67 | 0.37 |
| high | 59% | 0.28% | 0.36 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.079% | 16.6% | 985 |
| GME@2004-01-02 | GME | 0.070% | 14.6% | 2285 |
| GPRE@2006-03-15 | GPRE | -0.065% | -13.5% | 1869 |
| CD@2004-01-02 | CAR | 0.061% | 12.8% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.057% | 11.9% | 944 |
| CRC@2014-12-01 | CRC | 0.056% | 11.7% | 943 |
| INSM@2004-01-02 | INSM | 0.053% | 11.0% | 2055 |
| PRTA@2012-12-21 | PRTA | -0.046% | -9.6% | 1911 |
| LJPC@2004-01-02 | LJPC | -0.046% | -9.6% | 652 |
| INGN@2014-02-14 | INGN | 0.045% | 9.4% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00227 | 114.4% | 0.2599% | 5.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00197 | 130.4% | -0.2575% | -5.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00275 | 92.5% | -0.2544% | -5.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00238 | 103.9% | 0.2470% | 5.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00256 | 95.9% | 0.2454% | 5.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00250 | 92.8% | 0.2315% | 4.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00262 | 85.3% | 0.2236% | 4.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00213 | 103.9% | 0.2215% | 4.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00283 | -74.4% | -0.2103% | -4.4% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00283 | 72.7% | 0.2060% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 32% of the gross P&L (19% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.36% against 0.46%).
- Against the market: long side 0.19% a year (Sharpe 0.12), short side 0.23% (Sharpe 0.13; positive = its names lagged the market); long share 46%. Raw: long 8.06%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -96% | -0.44% | -0.42 | 0.34 |
| mid | 138% | 0.63% | 0.62 | 0.37 |
| high | 58% | 0.27% | 0.34 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.081% | 17.8% | 985 |
| GME@2004-01-02 | GME | 0.067% | 14.6% | 2285 |
| GPRE@2006-03-15 | GPRE | -0.060% | -13.1% | 1869 |
| CD@2004-01-02 | CAR | 0.058% | 12.8% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.057% | 12.5% | 944 |
| CRC@2014-12-01 | CRC | 0.053% | 11.7% | 943 |
| INSM@2004-01-02 | INSM | 0.052% | 11.4% | 2055 |
| INGN@2014-02-14 | INGN | 0.048% | 10.5% | 1616 |
| PRTA@2012-12-21 | PRTA | -0.045% | -9.8% | 1911 |
| TRIP@2011-12-21 | TRIP | -0.043% | -9.5% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00273 | 92.5% | -0.2521% | -5.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00192 | 130.4% | -0.2508% | -5.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00217 | 114.4% | 0.2487% | 5.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00239 | 103.9% | 0.2485% | 5.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00250 | 95.9% | 0.2398% | 5.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00250 | 92.8% | 0.2317% | 5.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00262 | 85.3% | 0.2236% | 4.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00203 | 103.9% | 0.2114% | 4.6% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00283 | 72.7% | 0.2060% | 4.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00277 | -74.4% | -0.2056% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.10 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **18,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
