# r2_nw39_channel_reaction_drift__g_rum

Single group RUM (rumors): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.30 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.24 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 34% / 103% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 17.0% |
| cost-model cost a year | 15.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -6.16% / 9.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | -0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.18 | -0.68 |
| residual Sharpe after momentum and reversal | 0.30 | -0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | -0.73 |
| rank IC x 100 | 0.10 | -0.06 |
| IC t-stat | 0.73 | -0.53 |
| P&L t-stat, gross, unsmoothed | 0.20 | -0.94 |
| Sharpe, gross, best-net half-life | 0.31 | -0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.86 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.31 | **0.30** | 0.08 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.18 | 0.18 | 0.03 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.06 | -0.03 | 0.01 | -0.10 | 0.06 | -0.06 | 0.01 | 0.04 | -0.04 | 0.10 | 0.01 | 0.08 | -0.03 | 0.04 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.18 | -0.89% | 1.86% | 14.7% |
| 2 | 0.07 | 0.31 | 0.72% | 2.14% | 17.0% |
| 5 | -0.60 | -0.42 | -5.66% | 1.55% | 12.3% |
| 10 | -0.13 | 0.02 | -1.30% | 1.25% | 9.9% |
| 20 | -0.50 | -0.37 | -4.77% | 1.00% | 7.9% |
| 40 | -0.83 | -0.66 | -4.28% | 0.64% | 5.1% |
| 60 | -0.94 | -0.77 | -4.46% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.04 | -0.05 | 0.07 | 0.04 | 0.29 | 0.03 | 0.15 | 0.17 | -0.00 | 0.03 | -0.08 | 0.05 | -0.03 | -0.00 | -0.13 | -0.11 | 0.18 | 0.11 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.23 | 0.20 | -0.09 | 0.34 | -0.10 | 0.20 | -0.09 |
| 2023 | -0.03 | 0.38 | 0.17 | -0.13 | -0.32 | 0.38 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.31

- Top 1% of name-days: 65% of the gross P&L (34% of the absolute contributions); top 10 names: 103%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 2.27% against 2.99%).
- Against the market: long side -6.16% a year (Sharpe -0.79), short side 9.11% (Sharpe 1.11; positive = its names lagged the market); long share -209%. Raw: long -8.45%, short 11.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.96% | 0.21 | 0.05 |
| mid | -35% | -1.03% | -0.22 | 0.11 |
| high | 103% | 3.07% | 0.38 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 2.748% | 91.8% | 28 |
| VRX@2004-01-02 | BHC | 2.022% | 67.6% | 180 |
| UBER@2019-05-10 | UBER | 1.697% | 56.7% | 128 |
| CUTR@2004-03-31 | CUTR | 1.632% | 54.5% | 21 |
| NVAX@2004-01-02 | NVAX | -1.425% | -47.6% | 120 |
| AUPH@2014-09-02 | AUPH | -1.401% | -46.8% | 184 |
| SI@2019-11-07 | SI | -1.189% | -39.7% | 12 |
| LRCX@2004-01-02 | LRCX | 1.172% | 39.1% | 89 |
| IIVI@2004-01-02 | COHR | -1.098% | -36.7% | 21 |
| VSCO@2021-08-03 | VSCO | -1.081% | -36.1% | 15 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-26 | CUBI@2013-05-16 | CUBI | 0.30511 | -16.0% | -4.8680% | -81.8% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.09663 | -43.3% | 4.1835% | 70.3% |  |
| 2023-04-11 | AUPH@2014-09-02 | AUPH | -0.29902 | 10.8% | -3.2416% | -54.5% |  |
| 2023-05-01 | FRC@2010-12-09 |  | -0.09986 | -30.0% | 2.9958% | 50.3% |  |
| 2023-01-31 | CUBI@2013-05-16 | CUBI | 0.32512 | 8.1% | 2.6264% | 44.1% |  |
| 2022-05-10 | VRX@2004-01-02 | BHC | -0.08860 | -27.1% | 2.4040% | 40.4% |  |
| 2023-03-22 | FRC@2010-12-09 | FRC | 0.14763 | -15.5% | -2.2842% | -38.4% |  |
| 2023-08-09 | CUTR@2004-03-31 | CUTR | -0.09614 | -22.5% | 2.1654% | 36.4% |  |
| 2023-02-02 | SI@2019-11-07 | SI | -0.07204 | 29.1% | -2.0982% | -35.3% |  |
| 2022-05-24 | APP@2021-04-15 | APP | 0.14448 | -12.8% | -1.8488% | -31.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 383% of the gross P&L (11% of the absolute contributions); top 10 names: 156%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.78% against 1.02%).
- Against the market: long side -6.90% a year (Sharpe -1.70), short side 7.91% (Sharpe 1.41; positive = its names lagged the market); long share -678%. Raw: long -11.31%, short 12.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.21% | -0.07 | 0.01 |
| mid | 325% | 3.31% | 1.09 | 0.04 |
| high | -204% | -2.08% | -0.47 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 2.763% | 271.5% | 20 |
| NVAX@2004-01-02 | NVAX | -1.882% | -184.9% | 26 |
| CUTR@2004-03-31 | CUTR | 1.599% | 157.2% | 3 |
| UBER@2019-05-10 | UBER | 1.435% | 141.0% | 28 |
| SQ@2015-11-19 | SQ | -1.346% | -132.3% | 8 |
| TSLA@2010-06-29 | TSLA | -1.300% | -127.7% | 80 |
| DMYI@2021-01-04 | IONQ | 1.143% | 112.3% | 13 |
| AMKR@2004-01-02 | AMKR | -0.908% | -89.3% | 7 |
| CARG@2017-10-12 | CARG | 0.839% | 82.4% | 10 |
| ALB@2004-01-02 | ALB | -0.759% | -74.6% | 9 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-09 | CUTR@2004-03-31 | CUTR | -0.12650 | -22.5% | 2.8494% | 140.8% |  |
| 2022-05-10 | VRX@2004-01-02 | BHC | -0.09395 | -27.1% | 2.5489% | 126.0% |  |
| 2022-03-14 | EBIX@2004-01-02 | EBIX | 0.13394 | -16.9% | -2.2599% | -111.7% |  |
| 2022-05-09 | VRX@2004-01-02 | BHC | -0.09560 | -19.6% | 1.8715% | 92.5% |  |
| 2022-05-09 | UBER@2019-05-10 | UBER | -0.15077 | -11.6% | 1.7465% | 86.3% |  |
| 2022-05-05 | DMYI@2021-01-04 | IONQ | -0.09580 | -16.9% | 1.6222% | 80.2% |  |
| 2022-05-24 | APP@2021-04-15 | APP | 0.11912 | -12.8% | -1.5243% | -75.3% |  |
| 2022-05-19 | APP@2021-04-15 | APP | 0.19092 | 8.0% | 1.5222% | 75.2% |  |
| 2022-03-07 | MU@2004-01-02 | MU | 0.19000 | -7.6% | -1.4404% | -71.2% |  |
| 2022-05-19 | NEWR@2014-12-12 | NEWR | -0.12294 | 9.6% | -1.1759% | -58.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.21 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **5,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
