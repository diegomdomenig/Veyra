# r2_ow80_activist_sub5__hold5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; only the first 5 sessions after each 13F report.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.35** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.33 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.35 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 48% / 61% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0195 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 15% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.35 | -0.19 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | -0.35 | -0.50 |
| residual Sharpe after momentum and reversal | -0.33 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.35 | -0.21 |
| rank IC x 100 | 0.30 | -0.03 |
| IC t-stat | 0.65 | -0.08 |
| P&L t-stat, gross, unsmoothed | -1.08 | -1.51 |
| Sharpe, gross, best-net half-life | -0.40 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.41 |
| best-net half-life | 40 | 40 |
| style R² | 0.16 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.35 | **-0.33** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.35 | -0.33 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.10 | 0.03 | -0.04 | 0.11 | -0.15 | -0.22 | -0.13 | 0.04 | 0.06 | 0.20 | 0.21 | 0.25 | -0.04 | 0.16 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.35 | -1.80% | 1.06% | 8.4% |
| 2 | -0.97 | -0.56 | -2.26% | 0.91% | 7.2% |
| 5 | -1.10 | -0.73 | -2.82% | 0.88% | 7.0% |
| 10 | -0.94 | -0.60 | -2.62% | 0.83% | 6.6% |
| 20 | -0.70 | -0.39 | -2.02% | 0.69% | 5.5% |
| 40 | -0.65 | -0.40 | -1.41% | 0.29% | 2.3% |
| 60 | -0.74 | -0.49 | -1.59% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.19 | -0.16 | -0.54 | -0.56 | -0.70 | -0.59 | -0.88 | -0.52 | -0.58 | -0.67 | 0.01 | 0.05 | 0.26 | -0.34 | -0.25 | 0.06 | -0.21 | -0.16 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.24 | 0.14 | -0.68 | 0.14 | -0.68 | 0.10 | -0.17 |
| 2013 | -0.32 | -0.17 | -0.94 | -0.17 | -0.94 | 1.17 | 0.88 |
| 2014 | 0.84 | 0.68 | -0.02 | 0.68 | -0.02 | -0.44 | -0.75 |
| 2015 | 0.28 | -1.16 | -1.47 | -1.16 | -1.47 | -1.81 | -2.07 |
| 2016 | 1.80 | -1.48 | -1.83 | -1.48 | -1.83 | 0.12 | -0.12 |
| 2017 | 0.02 | -0.13 | -0.75 | -0.13 | -0.75 | -1.06 | -1.35 |
| 2018 | 0.56 | -0.24 | -0.66 | -0.24 | -0.66 | -0.46 | -0.71 |
| 2019 | 0.55 | -1.12 | -1.48 | -1.12 | -1.48 | -0.24 | -0.50 |
| 2020 | -1.04 | 0.43 | -0.11 | 0.43 | -0.11 | -1.23 | -1.41 |
| 2021 | -0.80 | 0.42 | -0.30 | 0.42 | -0.30 | 0.46 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.35

- Top 1% of name-days: -28% of the gross P&L (48% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.71% against -0.71%).
- Against the market: long side -1.04% a year (Sharpe -0.49), short side 0.32% (Sharpe 0.44; positive = its names lagged the market); long share 145%. Raw: long 1.61%, short -2.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | -0.24% | -0.31 | 0.04 |
| mid | 110% | -0.78% | -0.50 | 0.04 |
| high | -43% | 0.31% | 0.23 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DECK@2004-01-02 | DECK | -0.618% | 86.8% | 380 |
| HPQ@2004-01-02 | HPQ | 0.210% | -29.5% | 380 |
| PCG@2004-01-02 | PCG | -0.201% | 28.3% | 380 |
| PLCM@2004-01-02 | PLCM | 0.187% | -26.3% | 213 |
| AA@2004-01-02 | HWM | 0.158% | -22.2% | 380 |
| AAP@2004-01-02 | AAP | -0.150% | 21.0% | 380 |
| FMC@2004-01-02 | FMC | -0.107% | 15.0% | 380 |
| NEWR@2014-12-12 | NEWR | 0.103% | -14.4% | 187 |
| TIVO@2004-01-02 |  | -0.102% | 14.3% | 340 |
| LBTYK@2005-09-07 | LBTYK | 0.089% | -12.5% | 237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-13 | DECK@2004-01-02 | DECK | 0.40301 | -5.4% | -2.1713% | 30.6% |  |
| 2015-11-11 | DECK@2004-01-02 | DECK | 0.37604 | -5.4% | -2.0222% | 28.5% |  |
| 2015-11-13 | DECK@2004-01-02 | DECK | 0.36833 | -5.0% | -1.8553% | 26.1% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | 0.04965 | -30.7% | -1.5231% | 21.4% |  |
| 2017-01-30 | THC@2004-01-02 | THC | 0.28787 | -5.0% | -1.4322% | 20.2% |  |
| 2014-01-03 | PLCM@2004-01-02 | PLCM | 0.34304 | 3.6% | 1.2295% | -17.3% |  |
| 2020-05-27 | AA@2004-01-02 | HWM | 0.16208 | 7.4% | 1.1914% | -16.8% |  |
| 2013-05-23 | HPQ@2004-01-02 | HPQ | 0.06158 | 17.1% | 1.0529% | -14.8% |  |
| 2012-06-19 | LAZ@2005-05-05 | LAZ | 0.14823 | 6.6% | 0.9841% | -13.9% |  |
| 2019-08-15 | PCG@2004-01-02 | PCG | 0.10067 | -9.7% | -0.9732% | 13.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.59 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **72,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
