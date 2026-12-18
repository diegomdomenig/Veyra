# r2_in1_buy_scaled__top

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; CEO, CFO, COO, president or chair only; size LB, decayed over 40 sessions (variant d).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.21 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.16 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -522% / 34% / -63% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.61 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0087 / 2.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.74 |
| annual return, net of 5 bps | -2.10% |
| daily turnover | 6.8% |
| cost-model cost a year | 3.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.08% / 0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.26 | -0.05 |
| residual Sharpe after momentum and reversal | -0.21 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.00 |
| rank IC x 100 | 0.46 | 0.09 |
| IC t-stat | 2.61 | 0.73 |
| P&L t-stat, gross, unsmoothed | -0.81 | -0.15 |
| Sharpe, gross, best-net half-life | -0.38 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.44 |
| best-net half-life | 2 | 2 |
| style R² | 0.16 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.26 | **-0.21** | -0.19 | 0.06 | 0.11 |
| unsmoothed (h0) | -0.26 | -0.21 | -0.19 | 0.06 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.11 | -0.10 | -0.05 | 0.02 | 0.05 | -0.31 | -0.11 | -0.19 | -0.06 | 0.17 | 0.22 | 0.20 | 0.22 | -0.10 | 0.16 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.26 | -2.21% | 1.26% | 10.0% |
| 2 | -0.80 | -0.38 | -2.10% | 0.86% | 6.8% |
| 5 | -0.86 | -0.50 | -2.22% | 0.69% | 5.5% |
| 10 | -0.89 | -0.56 | -2.23% | 0.57% | 4.5% |
| 20 | -0.90 | -0.61 | -2.20% | 0.46% | 3.7% |
| 40 | -0.89 | -0.61 | -2.07% | 0.38% | 3.0% |
| 60 | -0.86 | -0.60 | -1.96% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.43 | 0.42 | 0.44 | 0.46 | 0.43 | 0.40 | 0.41 | 0.45 | 0.41 | 0.48 | 0.48 | 0.51 | 0.50 | 0.50 | 0.46 | 0.46 | 0.48 | 0.48 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | -0.00 | -0.67 | -0.00 | -0.67 | -0.33 | -0.83 |
| 2013 | 0.49 | 0.57 | -0.02 | 0.57 | -0.02 | 0.53 | 0.07 |
| 2014 | 0.76 | -0.78 | -1.43 | -0.78 | -1.43 | -1.03 | -1.51 |
| 2015 | 0.11 | -1.36 | -1.86 | -1.36 | -1.86 | -1.41 | -1.78 |
| 2016 | -0.65 | 1.12 | 0.60 | 1.12 | 0.60 | 1.03 | 0.63 |
| 2017 | 0.71 | -1.25 | -1.85 | -1.25 | -1.85 | -0.92 | -1.35 |
| 2018 | 0.51 | -0.37 | -0.99 | -0.37 | -0.99 | -0.83 | -1.31 |
| 2019 | 1.03 | 0.74 | 0.17 | 0.74 | 0.17 | 0.75 | 0.33 |
| 2020 | 0.52 | -0.67 | -1.13 | -0.67 | -1.13 | -1.12 | -1.48 |
| 2021 | 0.71 | -0.40 | -0.99 | -0.40 | -0.99 | -0.23 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.26

- Top 1% of name-days: -522% of the gross P&L (34% of the absolute contributions); top 10 names: -63%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.42% against -0.70%).
- Against the market: long side -0.78% a year (Sharpe -0.22), short side 0.07% (Sharpe 0.03; positive = its names lagged the market); long share 109%. Raw: long 7.17%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.01% | 0.01 | 0.38 |
| mid | -12% | 0.09% | 0.05 | 0.33 |
| high | 114% | -0.80% | -0.61 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.137% | 19.6% | 649 |
| MTDR@2012-02-02 | MTDR | 0.132% | -19.0% | 1977 |
| VRX@2004-01-02 | BHC | 0.129% | -18.5% | 2502 |
| ASPS@2009-08-10 | ASPS | 0.110% | -15.8% | 2221 |
| POL@2004-01-02 | AVNT | 0.109% | -15.6% | 2502 |
| AXSM@2015-11-19 | AXSM | 0.097% | -13.8% | 682 |
| REXX@2007-07-25 | REXX | -0.092% | 13.1% | 839 |
| CLB@2004-01-02 | CLB | -0.091% | 13.1% | 2502 |
| OFG@2004-01-02 | OFG | 0.090% | -13.0% | 2502 |
| URGN@2017-05-04 | URGN | 0.090% | -12.9% | 286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01485 | -62.3% | -0.9251% | 13.3% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.01367 | 62.1% | 0.8489% | -12.2% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.02464 | -25.9% | -0.6375% | 9.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00810 | 76.3% | 0.6182% | -8.9% |  |
| 2021-08-06 | ACXM@2004-01-02 | RAMP | 0.02273 | 22.3% | 0.5058% | -7.3% |  |
| 2019-11-07 | LTRPA@2014-08-28 | LTRPA | 0.01587 | -28.7% | -0.4563% | 6.5% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01177 | -37.1% | -0.4371% | 6.3% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.01456 | -27.7% | -0.4039% | 5.8% |  |
| 2017-08-08 | DEPO@2004-01-02 | DEPO | 0.01190 | -33.4% | -0.3978% | 5.7% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01105 | -36.0% | -0.3977% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.43 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **13,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
