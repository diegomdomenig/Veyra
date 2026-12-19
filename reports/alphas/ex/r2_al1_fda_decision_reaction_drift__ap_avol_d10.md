# r2_al1_fda_decision_reaction_drift__ap_avol_d10

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 10.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 43% / 31% |
| rank IC (1 session ahead), mean | 0.0173 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 1.9% |
| cost-model cost a year | 2.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / 1.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.57 |
| residual Sharpe after momentum and reversal | 0.68 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.56 |
| rank IC x 100 | 1.73 | 2.61 |
| IC t-stat | 0.79 | 1.55 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.85 |
| Sharpe, gross, best-net half-life | 0.65 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.50 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.68** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.65 | 0.68 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.03 | 0.04 | -0.00 | -0.04 | -0.04 | 0.01 | -0.00 | -0.03 | -0.02 | 0.00 | 0.00 | -0.02 | -0.03 | 0.01 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 0.65 | 1.15% | 0.24% | 1.9% |
| 2 | 0.04 | 0.13 | 0.13% | 0.23% | 1.8% |
| 5 | 0.19 | 0.27 | 0.74% | 0.24% | 1.9% |
| 10 | 0.04 | 0.10 | 0.18% | 0.27% | 2.2% |
| 20 | 0.22 | 0.28 | 1.29% | 0.29% | 2.3% |
| 40 | 0.31 | 0.37 | 2.20% | 0.33% | 2.6% |
| 60 | 0.34 | 0.40 | 2.75% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.73 | 1.38 | 1.13 | 2.32 | 3.86 | 3.25 | 3.10 | -0.78 | 0.12 | 1.35 | 2.90 | 3.16 | 2.83 | 1.35 | -0.93 | -1.24 | -2.12 | -0.35 | -1.75 | -0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.55 | 0.17 | 0.05 | 0.17 | 0.05 | 0.17 | 0.05 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -1.95 | -0.10 | -0.18 | -0.10 | -0.18 | -0.10 | -0.18 |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | 18.21 | 1.92 | 1.88 | 1.92 | 1.88 | 1.92 | 1.88 |
| 2017 | 3.99 | -0.23 | -0.37 | -0.23 | -0.37 | -0.23 | -0.37 |
| 2018 | -1.87 | 0.04 | -0.12 | 0.04 | -0.12 | 0.04 | -0.12 |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | -2.47 | 1.38 | 1.20 | 1.38 | 1.20 | 1.38 | 1.20 |
| 2021 | 3.01 | 1.67 | 1.48 | 1.67 | 1.48 | 1.67 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 80% of the gross P&L (43% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.31% against 1.40%).
- Against the market: long side -0.21% a year (Sharpe -0.11), short side 1.61% (Sharpe 0.74; positive = its names lagged the market); long share -15%. Raw: long 1.01%, short 0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.89% | 0.59 | 0.01 |
| mid | 11% | 0.15% | 0.15 | 0.01 |
| high | 25% | 0.36% | 0.26 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PFE@2004-01-02 | PFE | -0.391% | -28.0% | 99 |
| EXEL@2004-01-02 | EXEL | 0.231% | 16.5% | 93 |
| MRK@2004-01-02 | MRK | 0.228% | 16.3% | 99 |
| ABBVw@2012-12-10 | ABBV | 0.222% | 15.9% | 95 |
| REGN@2004-01-02 | REGN | 0.222% | 15.9% | 99 |
| JNJ@2004-01-02 | JNJ | 0.180% | 12.9% | 99 |
| URGN@2017-05-04 | URGN | 0.151% | 10.8% | 28 |
| ICPT@2012-10-11 | ICPT | -0.139% | -10.0% | 95 |
| TGTX@2013-05-30 | TGTX | -0.137% | -9.8% | 82 |
| GBT@2015-08-12 | GBT | -0.127% | -9.1% | 80 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-09 | CHRS@2014-11-06 | CHRS | -0.17293 | -15.7% | 2.7179% | 19.5% |  |
| 2020-03-13 | PFE@2004-01-02 | PFE | -0.23743 | 9.0% | -2.1276% | -15.3% |  |
| 2018-11-15 | CHRS@2014-11-06 | CHRS | -0.18062 | 10.2% | -1.8457% | -13.2% |  |
| 2020-03-13 | JNJ@2004-01-02 | JNJ | 0.23571 | 7.1% | 1.6690% | 12.0% |  |
| 2018-11-12 | CHRS@2014-11-06 | CHRS | -0.17173 | 8.9% | -1.5201% | -10.9% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.13059 | 11.2% | 1.4664% | 10.5% |  |
| 2020-04-30 | URGN@2017-05-04 | URGN | -0.16190 | -8.9% | 1.4350% | 10.3% |  |
| 2016-06-02 | ICPT@2012-10-11 | ICPT | 0.17264 | 8.1% | 1.3944% | 10.0% |  |
| 2021-10-01 | MRK@2004-01-02 | MRK | 0.15441 | 8.4% | 1.2931% | 9.3% |  |
| 2020-06-24 | EPZM@2013-05-31 | EPZM | -0.11588 | -10.1% | 1.1759% | 8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 4.17 | -0.46 | 1.40 |

## Trials

Trials in this window, every evaluation counted: **75,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
