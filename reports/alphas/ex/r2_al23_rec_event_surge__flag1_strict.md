# r2_al23_rec_event_surge__flag1_strict

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 1, else 0; recall rows mapped by exact name match only (catalogue D7).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 35% / 58% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 2.98% |
| daily turnover | 4.6% |
| cost-model cost a year | 3.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 2.87% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.68 |
| residual Sharpe after momentum and reversal | 0.57 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.62 |
| rank IC x 100 | 0.02 | 0.58 |
| IC t-stat | 0.09 | 2.68 |
| P&L t-stat, gross, unsmoothed | 2.09 | 2.32 |
| Sharpe, gross, best-net half-life | 0.61 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.59 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.57** | 0.10 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.61 | 0.57 | 0.10 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | 0.09 | -0.01 | 0.00 | 0.03 | 0.04 | -0.02 | -0.02 | 0.02 | -0.05 | -0.06 | -0.10 | -0.06 | 0.03 | 0.02 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.61 | 2.98% | 0.58% | 4.6% |
| 2 | 0.40 | 0.52 | 2.47% | 0.51% | 4.0% |
| 5 | 0.39 | 0.50 | 2.41% | 0.48% | 3.8% |
| 10 | 0.34 | 0.45 | 2.12% | 0.44% | 3.5% |
| 20 | 0.26 | 0.37 | 1.55% | 0.41% | 3.2% |
| 40 | 0.07 | 0.18 | 0.41% | 0.38% | 3.0% |
| 60 | -0.08 | 0.03 | -0.42% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.03 | -0.06 | -0.02 | -0.04 | -0.04 | -0.02 | -0.02 | -0.01 | -0.03 | 0.07 | 0.08 | 0.09 | 0.11 | 0.05 | 0.01 | 0.08 | 0.05 | 0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.68 | -0.21 | -0.44 | -0.21 | -0.44 | -0.21 | -0.44 |
| 2014 | -0.40 | 1.54 | 1.37 | 1.54 | 1.37 | 1.54 | 1.37 |
| 2015 | 0.29 | 1.30 | 1.16 | 1.30 | 1.16 | 1.30 | 1.16 |
| 2016 | 1.48 | 1.13 | 0.99 | 1.13 | 0.99 | 1.13 | 0.99 |
| 2017 | -0.55 | -1.23 | -1.41 | -1.23 | -1.41 | -1.23 | -1.41 |
| 2018 | 0.02 | -0.19 | -0.37 | -0.19 | -0.37 | -0.19 | -0.37 |
| 2019 | -0.42 | 1.25 | 1.14 | 1.25 | 1.14 | 1.25 | 1.14 |
| 2020 | 0.06 | 0.96 | 0.85 | 0.96 | 0.85 | 0.96 | 0.85 |
| 2021 | -0.88 | 0.40 | 0.29 | 0.40 | 0.29 | 0.40 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: -3% of the gross P&L (35% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 3.23% against 3.78%).
- Against the market: long side 0.89% a year (Sharpe 0.19), short side 2.87% (Sharpe 0.40; positive = its names lagged the market); long share 24%. Raw: long 7.67%, short -3.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 2.23% | 0.48 | 0.29 |
| mid | 27% | 1.01% | 0.26 | 0.28 |
| high | 14% | 0.55% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 1.068% | 28.2% | 1616 |
| LCI@2004-01-02 | LCI | 0.770% | 20.4% | 1639 |
| IART@2004-01-02 | IART | -0.693% | -18.3% | 2226 |
| AKN@2004-11-24 | AKRX | 0.541% | 14.3% | 1470 |
| VRX@2004-01-02 | BHC | -0.515% | -13.6% | 2226 |
| SPNC@2004-01-02 |  | -0.387% | -10.2% | 842 |
| SVU@2004-01-02 |  | 0.385% | 10.2% | 548 |
| HAE@2004-01-02 | HAE | 0.371% | 9.8% | 2226 |
| QDEL@2004-01-02 | QDEL | 0.342% | 9.0% | 2226 |
| VRAY@2016-03-31 | VRAY | 0.321% | 8.5% | 273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.07311 | -54.0% | 3.9482% | 10.4% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.15103 | -22.9% | 3.4569% | 9.1% |  |
| 2019-05-13 | LCI@2004-01-02 | LCI | -0.15836 | -19.1% | 3.0240% | 8.0% |  |
| 2019-05-07 | LCI@2004-01-02 | LCI | -0.16054 | -15.4% | 2.4753% | 6.5% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.07436 | -33.3% | 2.4731% | 6.5% |  |
| 2016-08-16 | HAIN@2004-01-02 | HAIN | -0.07650 | -26.3% | 2.0129% | 5.3% |  |
| 2019-07-24 | IART@2004-01-02 | IART | -0.14053 | 14.0% | -1.9606% | -5.2% |  |
| 2015-10-23 | AKN@2004-11-24 | AKRX | -0.10761 | 17.5% | -1.8829% | -5.0% |  |
| 2015-08-06 | RDYN@2006-06-28 | CSII | -0.08928 | -20.9% | 1.8646% | 4.9% |  |
| 2021-07-30 | SILK@2019-04-04 | SILK | -0.14388 | 12.9% | -1.8510% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.40 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **77,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
