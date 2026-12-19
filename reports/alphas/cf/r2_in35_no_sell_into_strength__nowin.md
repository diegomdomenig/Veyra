# r2_in35_no_sell_into_strength__nowin

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) [dropped] the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere (does the window matter?).

Family IN, catalogue idea IN35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / -0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 17% / 82% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0360 / -2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.05% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.59 | -0.65 |
| residual Sharpe after momentum and reversal | 0.61 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.39 |
| rank IC x 100 | -0.13 | 0.32 |
| IC t-stat | -0.17 | 0.47 |
| P&L t-stat, gross, unsmoothed | -1.06 | -1.14 |
| Sharpe, gross, best-net half-life | 0.57 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.93 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.61** | 0.27 | -0.06 | 0.48 |
| unsmoothed (h0) | -0.59 | -0.62 | 0.07 | -0.17 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.33 | 0.04 | -0.14 | 0.07 | -0.27 | 0.61 | 0.18 | -0.02 | 0.39 | -0.01 | 0.09 | 0.04 | 0.07 | -0.04 | 0.49 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | -0.59 | -3.01% | 1.71% | 13.6% |
| 2 | -0.85 | -0.37 | -1.76% | 0.92% | 7.3% |
| 5 | -0.74 | -0.32 | -1.63% | 0.82% | 6.5% |
| 10 | -1.12 | -0.76 | -2.65% | 0.72% | 5.7% |
| 20 | -0.38 | -0.08 | -0.94% | 0.55% | 4.3% |
| 40 | -0.25 | 0.04 | -0.62% | 0.49% | 3.9% |
| 60 | 0.29 | 0.57 | 0.58% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.53 | -0.40 | 0.24 | -1.49 | -0.67 | -0.84 | -1.28 | -0.41 | -0.50 | 0.20 | 0.02 | -0.49 | -0.07 | -0.18 | -0.88 | 0.16 | -0.38 | 0.28 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.31 | 1.07 | 0.79 | -0.51 | -1.45 | 1.07 | 0.79 |
| 2023 | 0.19 | -0.08 | -0.39 | -0.72 | -1.44 | -0.08 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 62% of the gross P&L (17% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.25% against 1.16%).
- Against the market: long side 1.08% a year (Sharpe 0.35), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 95%. Raw: long 2.00%, short -0.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 1.20% | 1.25 | 0.27 |
| mid | 3% | 0.04% | 0.04 | 0.31 |
| high | -7% | -0.08% | -0.06 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BANF@2004-01-05 | BANF | 0.190% | 16.4% | 501 |
| JBL@2004-01-02 | JBL | 0.167% | 14.4% | 501 |
| BCC@2013-02-06 | BCC | 0.165% | 14.2% | 501 |
| MGRC@2004-01-02 | MGRC | 0.162% | 13.9% | 501 |
| RMBS@2004-01-02 | RMBS | 0.147% | 12.6% | 501 |
| VERX@2020-07-29 | VERX | 0.141% | 12.2% | 40 |
| SMG@2004-01-02 | SMG | -0.138% | -11.9% | 501 |
| MXL@2010-03-24 | MXL | -0.138% | -11.9% | 501 |
| FIC@2004-01-02 | FICO | 0.137% | 11.7% | 501 |
| BMI@2004-01-02 | BMI | 0.125% | 10.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-09 | VERX@2020-07-29 | VERX | 0.01856 | 21.0% | 0.3904% | 16.9% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00274 | -83.1% | -0.2275% | -9.8% | yes |
| 2022-02-23 | BCC@2013-02-06 | BCC | 0.00768 | -20.9% | -0.1602% | -6.9% |  |
| 2022-08-04 | USPH@2004-01-02 | USPH | 0.00549 | -26.9% | -0.1477% | -6.4% |  |
| 2022-05-10 | FGEN@2014-11-14 | FGEN | 0.00556 | 25.8% | 0.1435% | 6.2% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00112 | 109.2% | 0.1228% | 5.3% |  |
| 2022-01-28 | FIC@2004-01-02 | FICO | 0.00738 | 16.6% | 0.1223% | 5.3% |  |
| 2022-06-21 | ACAD@2004-05-27 | ACAD | 0.00359 | -33.3% | -0.1196% | -5.2% |  |
| 2023-11-06 | VERX@2020-07-29 | VERX | 0.02210 | -5.2% | -0.1143% | -4.9% |  |
| 2022-10-28 | CSL@2004-01-02 | CSL | 0.00737 | -15.4% | -0.1134% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.59

- Top 1% of name-days: 68% of the gross P&L (34% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.59 (return a year -1.22% against -1.23%).
- Against the market: long side -1.52% a year (Sharpe -0.65), short side 0.41% (Sharpe 0.29; positive = its names lagged the market); long share 136%. Raw: long 0.16%, short -1.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | 0.65% | 0.60 | 0.07 |
| mid | 107% | -1.32% | -1.33 | 0.08 |
| high | 45% | -0.56% | -0.46 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | -0.249% | 20.2% | 137 |
| RMBS@2004-01-02 | RMBS | 0.247% | -20.0% | 137 |
| BOKF@2004-01-02 | BOKF | 0.185% | -15.0% | 137 |
| GWRE@2012-01-25 | GWRE | -0.181% | 14.7% | 137 |
| WING@2015-06-12 | WING | 0.181% | -14.7% | 137 |
| CALX@2010-03-24 | CALX | 0.171% | -13.9% | 137 |
| COLL@2015-05-07 | COLL | -0.156% | 12.6% | 137 |
| TTMI@2004-01-02 | TTMI | -0.144% | 11.7% | 137 |
| FTV@2016-07-05 | FTV | -0.132% | 10.7% | 137 |
| BMI@2004-01-02 | BMI | 0.128% | -10.4% | 137 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-04 | USM@2004-01-02 | USM | 0.02198 | -22.4% | -0.4927% | 20.1% |  |
| 2023-06-02 | GWRE@2012-01-25 | GWRE | 0.02443 | -14.4% | -0.3524% | 14.4% |  |
| 2022-10-25 | CALX@2010-03-24 | CALX | 0.01893 | 18.3% | 0.3470% | -14.2% |  |
| 2022-11-03 | TTMI@2004-01-02 | TTMI | 0.01912 | -15.1% | -0.2894% | 11.8% |  |
| 2022-02-23 | BCC@2013-02-06 | BCC | 0.01041 | -20.9% | -0.2171% | 8.9% |  |
| 2022-10-26 | MANH@2004-01-02 | MANH | 0.01816 | -11.4% | -0.2073% | 8.5% |  |
| 2022-05-13 | YMAB@2018-09-21 | YMAB | 0.01200 | 15.7% | 0.1887% | -7.7% |  |
| 2023-05-03 | WING@2015-06-12 | WING | 0.02000 | 9.4% | 0.1871% | -7.6% |  |
| 2022-05-27 | ULTA@2007-10-25 | ULTA | 0.01479 | 12.5% | 0.1843% | -7.5% |  |
| 2022-04-29 | AOC@2004-01-02 | AON | 0.01931 | -9.3% | -0.1788% | 7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.40 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **5,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
