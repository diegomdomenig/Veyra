# r2_ow80_activist_sub5__a2_small_hold10

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half, first 10 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 215% / 50% / 128% |
| rank IC (1 session ahead), mean | -0.0070 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -2.27 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0082 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -2.59 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 9.1% |
| cost-model cost a year | 13.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.42% / -0.84% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 26% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.51 |
| residual Sharpe after momentum and reversal | 0.44 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.50 |
| rank IC x 100 | -0.70 | -0.39 |
| IC t-stat | -2.27 | -1.33 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.30 |
| Sharpe, gross, best-net half-life | 0.44 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.26 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.44** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.44 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | 0.00 | -0.02 | 0.00 | -0.00 | -0.02 | 0.00 | -0.02 | 0.03 | 0.00 | -0.05 | -0.02 | 0.01 | 0.00 | 0.01 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.44 | 0.38% | 1.14% | 9.1% |
| 2 | -0.11 | 0.20 | -0.35% | 0.93% | 7.4% |
| 5 | -0.25 | 0.04 | -0.87% | 0.89% | 7.0% |
| 10 | -0.64 | -0.34 | -2.10% | 0.84% | 6.7% |
| 20 | -0.49 | -0.17 | -1.50% | 0.75% | 6.0% |
| 40 | -0.43 | -0.20 | -1.07% | 0.33% | 2.6% |
| 60 | -0.49 | -0.25 | -1.17% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.70 | -0.46 | -0.55 | -0.82 | -0.44 | -0.10 | -0.01 | 0.21 | 0.12 | 0.10 | 0.12 | 0.35 | 0.34 | -0.18 | 0.06 | 0.01 | 0.18 | -0.11 | 0.37 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | 0.59 | 0.30 | 0.59 | 0.30 | 0.59 | 0.30 |
| 2013 | -1.63 | -1.00 | -1.56 | -1.00 | -1.56 | -1.00 | -1.56 |
| 2014 | -0.10 | 0.32 | -0.05 | 0.32 | -0.05 | 0.32 | -0.05 |
| 2015 | -0.72 | 1.97 | 1.39 | 1.97 | 1.39 | 1.97 | 1.39 |
| 2016 | -1.14 | 0.83 | 0.17 | 0.83 | 0.17 | 0.83 | 0.17 |
| 2017 | -0.43 | 0.60 | 0.35 | 0.60 | 0.35 | 0.60 | 0.35 |
| 2018 | -1.48 | -0.23 | -0.67 | -0.23 | -0.67 | -0.23 | -0.67 |
| 2019 | -0.08 | 1.98 | 1.75 | 1.98 | 1.75 | 1.98 | 1.75 |
| 2020 | -0.39 | -0.32 | -0.59 | -0.32 | -0.59 | -0.32 | -0.59 |
| 2021 | -0.07 | 0.07 | -0.39 | 0.07 | -0.39 | 0.07 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 215% of the gross P&L (50% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.50% against 1.59%).
- Against the market: long side 2.42% a year (Sharpe 0.65), short side -0.84% (Sharpe -0.62; positive = its names lagged the market); long share 153%. Raw: long 5.08%, short -3.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.37% | 0.16 | 0.11 |
| mid | 119% | 1.89% | 0.57 | 0.10 |
| high | -43% | -0.67% | -0.90 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QURE@2014-02-05 | QURE | 0.753% | 47.5% | 327 |
| NKTR@2004-01-02 | NKTR | 0.601% | 37.9% | 649 |
| AZPN@2004-01-02 | AZPN | 0.411% | 25.9% | 649 |
| VG@2006-05-24 | VG | 0.349% | 22.0% | 368 |
| BHE@2004-01-02 | BHE | -0.330% | -20.8% | 649 |
| CCMP@2004-01-02 | CCMP | 0.322% | 20.3% | 649 |
| UTIW@2004-01-02 | UTIW | -0.309% | -19.5% | 257 |
| CKP@2004-01-02 |  | 0.251% | 15.8% | 280 |
| DBRN@2004-01-02 | ASNA | -0.243% | -15.3% | 318 |
| MPET@2004-01-02 | TELL | 0.221% | 13.9% | 142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.11213 | 42.6% | 4.7819% | 30.2% |  |
| 2012-12-06 | UTIW@2004-01-02 | UTIW | 0.42755 | -8.2% | -3.5163% | -22.2% |  |
| 2020-02-18 | VG@2006-05-24 | VG | 0.18746 | 18.0% | 3.3688% | 21.3% |  |
| 2012-02-01 | AZPN@2004-01-02 | AZPN | 0.25533 | 12.6% | 3.2182% | 20.3% |  |
| 2019-06-04 | QURE@2014-02-05 | QURE | 0.33095 | 9.4% | 3.1231% | 19.7% |  |
| 2020-06-29 | HI@2008-04-01 | HI | 0.37120 | 7.9% | 2.9353% | 18.5% |  |
| 2019-06-03 | QURE@2014-02-05 | QURE | 0.32508 | 9.0% | 2.9214% | 18.4% |  |
| 2014-11-17 | DBRN@2004-01-02 | ASNA | 0.35230 | -8.1% | -2.8522% | -18.0% |  |
| 2018-12-03 | MPET@2004-01-02 | TELL | 0.36532 | 6.9% | 2.5264% | 15.9% |  |
| 2016-07-08 | CCMP@2004-01-02 | CCMP | 0.30489 | 6.0% | 1.8396% | 11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.85 | -1.15 |

## Trials

Trials in this window, every evaluation counted: **72,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
