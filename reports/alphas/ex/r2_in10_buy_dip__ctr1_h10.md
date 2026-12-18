# r2_in10_buy_dip__ctr1_h10

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale: purchases above 1 bp count for, smaller ones against) on the events with Z <= -2, L = 10, decayed over 10 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 52% / 69% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.40 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.35 | 0.33 |
| residual Sharpe after momentum and reversal | 0.49 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.37 |
| rank IC x 100 | 0.06 | -0.04 |
| IC t-stat | 0.11 | -0.07 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.95 |
| Sharpe, gross, best-net half-life | 0.27 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.17 |
| best-net half-life | 60 | 10 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.49** | -0.00 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.35 | 0.49 | -0.00 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.01 | -0.07 | 0.07 | -0.08 | 0.03 | 0.06 | 0.02 | -0.00 | -0.04 | -0.04 | -0.12 | -0.09 | 0.02 | 0.04 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.35 | -0.11% | 0.56% | 4.5% |
| 2 | -0.08 | 0.27 | -0.11% | 0.44% | 3.5% |
| 5 | -0.06 | 0.24 | -0.09% | 0.42% | 3.3% |
| 10 | 0.04 | 0.32 | 0.06% | 0.41% | 3.3% |
| 20 | -0.03 | 0.22 | -0.06% | 0.44% | 3.5% |
| 40 | -0.01 | 0.20 | -0.03% | 0.35% | 2.8% |
| 60 | 0.05 | 0.27 | 0.12% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.39 | -0.06 | -0.72 | -0.82 | -0.83 | -1.36 | -1.24 | -0.54 | -0.30 | -0.27 | 0.16 | -0.32 | -0.48 | -0.86 | -0.59 | 0.02 | -0.51 | -0.22 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | -0.77 | -1.17 | -0.77 | -1.17 | 0.49 | 0.28 |
| 2013 | 5.66 | -1.00 | -1.15 | -1.00 | -1.15 | 1.67 | 1.48 |
| 2014 | 0.70 | 1.30 | 0.64 | 1.30 | 0.64 | 1.05 | 0.87 |
| 2015 | -0.32 | 0.69 | 0.19 | 0.69 | 0.19 | -0.38 | -0.58 |
| 2016 | -1.37 | 1.14 | 0.51 | 1.14 | 0.51 | -0.30 | -0.54 |
| 2017 | -1.99 | -0.66 | -1.14 | -0.66 | -1.14 | -0.70 | -0.97 |
| 2018 | -0.35 | -0.93 | -1.66 | -0.93 | -1.66 | -0.30 | -0.57 |
| 2019 | 0.79 | 0.59 | -0.10 | 0.59 | -0.10 | 0.48 | 0.22 |
| 2020 | 3.13 | 1.72 | 1.50 | 1.72 | 1.50 | 0.73 | 0.48 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 86% of the gross P&L (52% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.41% against 0.47%).
- Against the market: long side 0.13% a year (Sharpe 0.08), short side 0.34% (Sharpe 0.19; positive = its names lagged the market); long share 28%. Raw: long 1.18%, short -0.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.31% | 0.25 | 0.04 |
| mid | 63% | 0.30% | 0.24 | 0.03 |
| high | -29% | -0.14% | -0.15 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.154% | 32.4% | 232 |
| LPI@2011-12-15 | LPI | 0.116% | 24.5% | 170 |
| AXL@2004-01-02 | AXL | 0.105% | 22.1% | 254 |
| VVI@2004-01-02 | VVI | 0.102% | 21.6% | 259 |
| EAT@2004-01-02 | EAT | 0.098% | 20.5% | 259 |
| CHGO@2004-01-02 | BJRI | -0.094% | -19.8% | 259 |
| RLGY@2012-10-11 | RLGY | -0.088% | -18.5% | 232 |
| FOSL@2004-01-02 | FOSL | 0.087% | 18.4% | 232 |
| AMHC@2004-01-02 | TVTY | -0.083% | -17.6% | 259 |
| UNT@2004-01-02 | UNT | -0.071% | -14.9% | 222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01297 | -64.1% | 0.8314% | 17.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01284 | -61.3% | 0.7865% | 16.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01294 | -52.5% | -0.6799% | -14.3% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01250 | -51.4% | -0.6425% | -13.5% |  |
| 2016-03-03 | SM@2004-01-02 | SM | -0.01782 | 31.8% | -0.5659% | -11.9% |  |
| 2015-11-30 | ACTY@2004-02-05 | PEIX | 0.01947 | 21.1% | 0.4111% | 8.7% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | -0.01454 | -27.9% | 0.4062% | 8.6% |  |
| 2020-04-06 | PLCE@2004-01-02 | PLCE | 0.01194 | 33.9% | 0.4043% | 8.5% |  |
| 2017-11-21 | OSUR@2004-01-02 | OSUR | -0.02064 | 18.6% | -0.3829% | -8.1% |  |
| 2015-08-27 | BAS@2005-12-09 | BAS | 0.02016 | 18.7% | 0.3762% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | -0.23 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **40,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
