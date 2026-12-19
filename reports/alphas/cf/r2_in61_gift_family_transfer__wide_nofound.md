# r2_in61_gift_family_transfer__wide_nofound

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account of any nature but a charity's (the stock stays in the insider's reported holdings) dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; owners whose stake is worth < 1% of the market cap at E - 1 (not founders).

Family IN, catalogue idea IN61; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 175% / 22% / 18% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.98 |
| residual Sharpe after momentum and reversal | 0.90 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 1.07 |
| rank IC x 100 | -0.28 | 0.68 |
| IC t-stat | -0.97 | 2.58 |
| P&L t-stat, gross, unsmoothed | 1.25 | 1.45 |
| Sharpe, gross, best-net half-life | 0.80 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.64 |
| best-net half-life | 5 | 0 |
| style R² | 0.06 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.90** | -0.03 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.88 | 0.90 | -0.03 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | 0.08 | 0.02 | 0.02 | 0.12 | -0.12 | -0.06 | 0.02 | -0.12 | 0.01 | -0.03 | 0.06 | -0.02 | 0.11 | 0.06 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.88 | 0.53% | 0.49% | 3.9% |
| 2 | 0.35 | 0.80 | 0.51% | 0.40% | 3.2% |
| 5 | 0.37 | 0.80 | 0.53% | 0.37% | 3.0% |
| 10 | 0.36 | 0.77 | 0.52% | 0.35% | 2.8% |
| 20 | 0.32 | 0.73 | 0.45% | 0.33% | 2.6% |
| 40 | 0.27 | 0.69 | 0.36% | 0.30% | 2.4% |
| 60 | 0.21 | 0.62 | 0.27% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.28 | -0.30 | -0.30 | -0.25 | -0.24 | -0.25 | -0.22 | -0.24 | -0.24 | -0.25 | -0.28 | -0.27 | -0.25 | -0.26 | -0.29 | -0.27 | -0.28 | -0.25 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.15 | -0.16 | -0.69 | -0.16 | -0.69 | -0.21 | -0.66 |
| 2023 | -0.41 | 1.95 | 1.45 | 1.95 | 1.45 | 1.82 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 175% of the gross P&L (22% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.30% against 1.27%).
- Against the market: long side 1.05% a year (Sharpe 0.60), short side 0.16% (Sharpe 0.14; positive = its names lagged the market); long share 87%. Raw: long 2.01%, short -0.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.04% | -0.04 | 0.19 |
| mid | 102% | 1.30% | 1.00 | 0.26 |
| high | 1% | 0.01% | 0.01 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCSS@2004-01-02 | SNBR | -0.215% | -17.0% | 501 |
| BIGC@2020-08-05 | BIGC | -0.197% | -15.5% | 501 |
| CENX@2004-01-02 | CENX | 0.191% | 15.0% | 480 |
| ESTC@2018-10-05 | ESTC | 0.172% | 13.5% | 501 |
| WWW@2004-01-02 | WWW | -0.161% | -12.7% | 501 |
| ANET@2014-06-06 | ANET | 0.155% | 12.2% | 501 |
| MOG.A@2004-01-02 | MOG.A | 0.151% | 11.9% | 501 |
| DISH@2004-01-02 | DISH | -0.148% | -11.7% | 461 |
| AMD@2004-01-02 | AMD | 0.140% | 11.0% | 501 |
| RBLX@2021-03-10 | RBLX | 0.139% | 10.9% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00379 | 53.7% | 0.2039% | 8.1% |  |
| 2023-11-02 | CFLT@2021-06-24 | CFLT | 0.00478 | -42.1% | -0.2013% | -8.0% |  |
| 2022-11-01 | VRNS@2014-02-28 | VRNS | 0.00552 | -35.5% | -0.1960% | -7.8% |  |
| 2023-12-01 | ESTC@2018-10-05 | ESTC | 0.00504 | 37.1% | 0.1873% | 7.4% |  |
| 2023-02-10 | LYFT@2019-03-29 | LYFT | 0.00458 | -36.4% | -0.1670% | -6.6% |  |
| 2022-11-04 | BIGC@2020-08-05 | BIGC | 0.00527 | -30.1% | -0.1586% | -6.3% |  |
| 2023-11-02 | ROKU@2017-09-28 | ROKU | 0.00485 | 30.7% | 0.1491% | 5.9% |  |
| 2023-07-17 | APLS@2017-11-09 | APLS | 0.00389 | -37.9% | -0.1475% | -5.8% |  |
| 2022-10-03 | VSAT@2004-01-02 | VSAT | 0.00544 | 26.9% | 0.1465% | 5.8% |  |
| 2022-11-03 | CEY@2004-01-02 | FIS | 0.00520 | -28.0% | -0.1457% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.39 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **6,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
