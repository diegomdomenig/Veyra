# r2_ow80_activist_sub5__a2_rise_hold5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, shares up >= 20% or NEW, first 5 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.17 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 440% / 44% / 85% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0143 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.66 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 8.5% |
| cost-model cost a year | 6.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.09 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.16 | 0.05 |
| residual Sharpe after momentum and reversal | 0.17 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.04 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 0.19 | 0.21 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.15 |
| Sharpe, gross, best-net half-life | 0.15 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.16 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.16 | **0.17** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.16 | 0.16 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.01 | 0.00 | -0.03 | 0.00 | -0.03 | -0.01 | -0.02 | 0.05 | 0.01 | 0.01 | 0.01 | 0.02 | -0.01 | 0.01 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.16 | -0.95% | 1.37% | 10.9% |
| 2 | -0.21 | 0.16 | -0.65% | 1.10% | 8.7% |
| 5 | -0.19 | 0.15 | -0.66% | 1.07% | 8.5% |
| 10 | -0.42 | -0.05 | -1.25% | 0.95% | 7.5% |
| 20 | -0.39 | -0.04 | -1.06% | 0.74% | 5.9% |
| 40 | -0.72 | -0.45 | -1.49% | 0.32% | 2.5% |
| 60 | -0.83 | -0.55 | -1.69% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.26 | -0.34 | -0.52 | -0.73 | -0.84 | -0.35 | -0.74 | -0.15 | 0.11 | 0.31 | 0.39 | 0.52 | -0.24 | -0.84 | -0.62 | -0.07 | -0.33 | -0.11 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.40 | 0.79 | 0.13 | 0.44 | -0.50 | 0.81 | 0.22 |
| 2013 | 0.68 | -0.88 | -1.50 | -1.18 | -1.97 | -0.86 | -1.40 |
| 2014 | 0.41 | 1.08 | 0.45 | 0.31 | -0.48 | 1.09 | 0.57 |
| 2015 | -0.06 | -0.98 | -1.32 | -1.15 | -1.55 | -0.02 | -0.32 |
| 2016 | -1.17 | -0.70 | -1.32 | 0.33 | -0.56 | -1.22 | -1.77 |
| 2017 | 0.10 | 1.14 | 0.98 | 1.04 | 0.86 | 0.52 | 0.36 |
| 2018 | -1.06 | -0.69 | -1.02 | -0.66 | -1.32 | -0.26 | -0.55 |
| 2019 | 0.20 | 1.16 | 0.52 | 1.24 | 0.65 | 1.13 | 0.58 |
| 2020 | -1.97 | -0.35 | -0.78 | -0.07 | -0.68 | -0.72 | -1.09 |
| 2021 | 2.01 | 1.09 | 0.66 | 1.01 | 0.58 | 1.51 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.16

- Top 1% of name-days: 440% of the gross P&L (44% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.35% against 0.51%).
- Against the market: long side 0.85% a year (Sharpe 0.27), short side -0.34% (Sharpe -0.34; positive = its names lagged the market); long share 166%. Raw: long 3.23%, short -2.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -69% | -0.35% | -0.25 | 0.07 |
| mid | 140% | 0.72% | 0.28 | 0.09 |
| high | 28% | 0.15% | 0.10 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.751% | 145.9% | 709 |
| BHE@2004-01-02 | BHE | -0.491% | -95.4% | 709 |
| DECK@2004-01-02 | DECK | -0.384% | -74.6% | 709 |
| PLCM@2004-01-02 | PLCM | 0.223% | 43.4% | 403 |
| TRGP@2010-12-07 | TRGP | -0.202% | -39.1% | 709 |
| SSP@2004-01-02 | SSP | 0.189% | 36.8% | 538 |
| BKD@2005-11-22 | BKD | 0.182% | 35.4% | 616 |
| SLM@2004-01-02 | SLM | 0.166% | 32.2% | 709 |
| CKP@2004-01-02 |  | 0.141% | 27.5% | 368 |
| OEH@2004-01-02 | BEL | -0.140% | -27.3% | 564 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.15006 | 42.6% | 6.3993% | 124.4% |  |
| 2018-04-26 | BHE@2004-01-02 | BHE | 0.28489 | -9.5% | -2.7044% | -52.6% |  |
| 2015-11-11 | DECK@2004-01-02 | DECK | 0.37604 | -5.4% | -2.0222% | -39.3% |  |
| 2015-11-13 | DECK@2004-01-02 | DECK | 0.36829 | -5.0% | -1.8551% | -36.1% |  |
| 2014-01-03 | PLCM@2004-01-02 | PLCM | 0.34276 | 3.6% | 1.2285% | 23.9% |  |
| 2016-11-14 | SSP@2004-01-02 | SSP | 0.34709 | 3.2% | 1.1087% | 21.6% |  |
| 2021-12-29 | FD@2004-01-02 | M | 0.31041 | 3.6% | 1.1082% | 21.5% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | 0.03402 | -30.7% | -1.0436% | -20.3% |  |
| 2018-04-27 | BHE@2004-01-02 | BHE | 0.28241 | -3.6% | -1.0214% | -19.9% |  |
| 2018-10-11 | PPG@2004-01-02 | PPG | 0.30102 | -3.2% | -0.9732% | -18.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 422% of the gross P&L (47% of the absolute contributions); top 10 names: 148%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.31% against 0.47%).
- Against the market: long side 0.61% a year (Sharpe 0.21), short side -0.13% (Sharpe -0.14; positive = its names lagged the market); long share 126%. Raw: long 3.48%, short -3.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.15% | -0.15 | 0.05 |
| mid | 108% | 0.51% | 0.20 | 0.06 |
| high | 25% | 0.12% | 0.09 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.669% | 142.3% | 462 |
| DECK@2004-01-02 | DECK | -0.384% | -81.6% | 462 |
| PLCM@2004-01-02 | PLCM | 0.239% | 50.9% | 268 |
| SSP@2004-01-02 | SSP | 0.180% | 38.2% | 345 |
| OEH@2004-01-02 | BEL | -0.151% | -32.1% | 369 |
| AA@2004-01-02 | HWM | 0.133% | 28.3% | 462 |
| NEWR@2014-12-12 | NEWR | 0.123% | 26.1% | 239 |
| VRX@2004-01-02 | BHC | -0.110% | -23.4% | 462 |
| PCG@2004-01-02 | PCG | -0.104% | -22.0% | 462 |
| AHC@2004-01-02 | HES | 0.099% | 21.0% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.15006 | 42.6% | 6.3993% | 136.2% |  |
| 2015-11-11 | DECK@2004-01-02 | DECK | 0.37604 | -5.4% | -2.0222% | -43.0% |  |
| 2015-11-13 | DECK@2004-01-02 | DECK | 0.36833 | -5.0% | -1.8553% | -39.5% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | 0.04365 | -30.7% | -1.3390% | -28.5% |  |
| 2012-06-19 | LAZ@2005-05-05 | LAZ | 0.19548 | 6.6% | 1.2978% | 27.6% |  |
| 2014-01-03 | PLCM@2004-01-02 | PLCM | 0.34304 | 3.6% | 1.2295% | 26.2% |  |
| 2020-05-27 | AA@2004-01-02 | HWM | 0.16208 | 7.4% | 1.1914% | 25.4% |  |
| 2016-11-14 | SSP@2004-01-02 | SSP | 0.34709 | 3.2% | 1.1087% | 23.6% |  |
| 2021-12-29 | FD@2004-01-02 | M | 0.31041 | 3.6% | 1.1082% | 23.6% |  |
| 2012-06-25 | LAZ@2005-05-05 | LAZ | 0.39530 | -2.5% | -0.9741% | -20.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.40 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **72,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
