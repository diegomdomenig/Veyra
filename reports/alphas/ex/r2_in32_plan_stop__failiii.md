# r2_in32_plan_stop__failiii

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; doubt clause: only stops that FAIL condition (iii) (price below the plan's range: mechanical pauses).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 631% / 29% / 138% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0034 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / -0.19% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.13 |
| residual Sharpe after momentum and reversal | 0.30 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.19 |
| rank IC x 100 | 0.18 | -0.30 |
| IC t-stat | 0.78 | -1.68 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.37 |
| Sharpe, gross, best-net half-life | 0.25 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.30** | -0.06 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.20 | 0.23 | -0.06 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.05 | 0.09 | 0.01 | 0.00 | 0.13 | -0.14 | 0.04 | 0.16 | -0.08 | -0.18 | -0.19 | -0.14 | -0.18 | 0.16 | 0.19 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.20 | -0.34% | 0.81% | 6.4% |
| 2 | -0.15 | 0.08 | -0.49% | 0.56% | 4.4% |
| 5 | -0.13 | 0.07 | -0.44% | 0.48% | 3.8% |
| 10 | -0.06 | 0.14 | -0.20% | 0.45% | 3.6% |
| 20 | -0.22 | -0.03 | -0.72% | 0.40% | 3.2% |
| 40 | -0.09 | 0.11 | -0.27% | 0.35% | 2.8% |
| 60 | 0.04 | 0.25 | 0.10% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.19 | 0.19 | 0.17 | 0.20 | 0.18 | 0.21 | 0.22 | 0.18 | 0.12 | 0.12 | 0.10 | 0.11 | 0.19 | 0.18 | 0.14 | 0.13 | 0.12 | 0.14 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | -2.07 | -2.31 | 0.12 | -0.24 | -2.07 | -2.31 |
| 2013 | 0.30 | 1.72 | 1.52 | 0.31 | 0.11 | 1.72 | 1.52 |
| 2014 | 1.19 | 1.31 | 1.09 | 2.31 | 1.95 | 1.31 | 1.09 |
| 2015 | 0.05 | 0.55 | 0.30 | 0.95 | 0.58 | 0.55 | 0.30 |
| 2016 | -0.18 | -1.11 | -1.30 | -1.47 | -1.76 | -1.11 | -1.30 |
| 2017 | -0.22 | 0.08 | -0.12 | -0.21 | -0.58 | 0.08 | -0.12 |
| 2018 | -0.07 | 1.20 | 1.01 | 0.85 | 0.57 | 1.20 | 1.01 |
| 2019 | -0.15 | 0.67 | 0.42 | -0.36 | -0.69 | 0.67 | 0.42 |
| 2020 | -1.14 | 1.20 | 0.99 | 1.18 | 0.91 | 1.20 | 0.99 |
| 2021 | 1.40 | -1.01 | -1.19 | -0.96 | -1.21 | -1.01 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: 631% of the gross P&L (29% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.93% against 0.68%).
- Against the market: long side 0.88% a year (Sharpe 0.25), short side -0.19% (Sharpe -0.10; positive = its names lagged the market); long share 128%. Raw: long 8.50%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.06% | 0.04 | 0.32 |
| mid | -62% | -0.42% | -0.29 | 0.32 |
| high | 153% | 1.04% | 0.77 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRTX@2004-01-02 | VRTX | 0.159% | 23.4% | 2425 |
| ILMN@2004-01-02 | ILMN | 0.143% | 21.0% | 2425 |
| SNAP@2017-03-02 | SNAP | 0.123% | 18.2% | 967 |
| JBL@2004-01-02 | JBL | 0.117% | 17.2% | 2425 |
| DXCM@2005-04-14 | DXCM | 0.113% | 16.6% | 2425 |
| AMRS@2010-09-28 | AMRS | -0.104% | -15.2% | 266 |
| CCXI@2012-02-08 | CCXI | 0.102% | 15.0% | 483 |
| STMP@2004-01-02 |  | 0.098% | 14.4% | 2383 |
| LASR@2018-04-26 | LASR | 0.096% | 14.2% | 588 |
| UPWK@2018-10-03 | UPWK | 0.088% | 13.0% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.01147 | -65.9% | -0.7553% | -11.1% |  |
| 2014-01-31 | SZYM@2011-05-27 | SZYM | 0.01866 | 32.8% | 0.6112% | 9.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00625 | 96.0% | 0.5994% | 8.8% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00939 | -60.0% | -0.5632% | -8.3% |  |
| 2017-09-19 | SNCR@2006-06-15 | SNCR | 0.01355 | -41.4% | -0.5605% | -8.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00671 | 74.3% | 0.4984% | 7.3% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | 0.00780 | 61.5% | 0.4793% | 7.1% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00798 | 58.0% | 0.4634% | 6.8% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00674 | 68.1% | 0.4585% | 6.8% |  |
| 2018-10-22 | ADRO@2015-04-15 | ADRO | 0.01485 | -29.5% | -0.4374% | -6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 738% of the gross P&L (40% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.97% against 0.67%).
- Against the market: long side 1.17% a year (Sharpe 0.29), short side -0.49% (Sharpe -0.26; positive = its names lagged the market); long share 173%. Raw: long 6.71%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.26% | -0.12 | 0.26 |
| mid | -64% | -0.43% | -0.22 | 0.27 |
| high | 203% | 1.36% | 0.75 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ILMN@2004-01-02 | ILMN | 0.266% | 39.7% | 1995 |
| LNKD@2011-05-19 |  | 0.181% | 27.0% | 895 |
| W@2014-10-02 | W | -0.160% | -23.8% | 1298 |
| DXCM@2005-04-14 | DXCM | 0.156% | 23.4% | 1995 |
| AAOI@2013-09-26 | AAOI | 0.137% | 20.5% | 1277 |
| WORK@2019-06-20 |  | 0.132% | 19.8% | 134 |
| FNKO@2017-11-02 | FNKO | -0.132% | -19.7% | 348 |
| AMRS@2010-09-28 | AMRS | -0.131% | -19.6% | 248 |
| AMD@2004-01-02 | AMD | 0.124% | 18.5% | 1234 |
| AAC@2014-10-02 | AAC | -0.121% | -18.1% | 338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.01456 | 71.6% | 1.0418% | 15.6% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.01998 | -50.9% | -1.0172% | -15.2% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.01641 | -55.8% | -0.9148% | -13.7% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | 0.01482 | 61.5% | 0.9110% | 13.6% |  |
| 2020-11-25 | WORK@2019-06-20 | WORK | 0.02262 | 37.6% | 0.8503% | 12.7% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.01456 | 58.0% | 0.8452% | 12.6% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.01280 | -65.9% | -0.8429% | -12.6% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01220 | 68.1% | 0.8303% | 12.4% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | 0.01587 | -46.0% | -0.7305% | -10.9% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.01062 | 68.7% | 0.7292% | 10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.06 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **70,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
