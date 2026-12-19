# r2_nw39_channel_reaction_drift__g_asset

Single group ASSET (asset sales): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.35 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 35% / 68% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0058 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.31 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 4.5% |
| cost-model cost a year | 3.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -3.18% / 5.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.22.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | -0.06 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | -0.33 | -0.16 |
| residual Sharpe after momentum and reversal | 0.39 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | -0.06 |
| rank IC x 100 | -0.02 | -0.11 |
| IC t-stat | -0.22 | -1.66 |
| P&L t-stat, gross, unsmoothed | -1.31 | -0.48 |
| Sharpe, gross, best-net half-life | 0.33 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | -0.25 |
| best-net half-life | 20 | 10 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.33 | **0.39** | -0.02 | -0.10 | 0.00 |
| unsmoothed (h0) | -0.33 | -0.33 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.05 | 0.01 | 0.02 | -0.00 | 0.02 | -0.02 | 0.07 | -0.03 | 0.02 | -0.00 | -0.02 | 0.01 | -0.02 | -0.02 | 0.01 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.33 | -1.11% | 0.50% | 4.0% |
| 2 | -0.26 | -0.03 | -0.97% | 0.79% | 6.3% |
| 5 | -0.25 | -0.07 | -1.04% | 0.68% | 5.4% |
| 10 | 0.04 | 0.20 | 0.22% | 0.66% | 5.2% |
| 20 | 0.20 | 0.33 | 1.16% | 0.56% | 4.5% |
| 40 | 0.08 | 0.22 | 0.40% | 0.50% | 4.0% |
| 60 | -0.19 | -0.02 | -0.73% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.03 | 0.11 | 0.09 | 0.13 | -0.10 | 0.03 | 0.08 | 0.02 | -0.09 | 0.01 | 0.01 | -0.09 | 0.05 | -0.03 | 0.05 | 0.12 | -0.03 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.09 | -0.26 | 0.86 | 0.42 | -0.09 | -0.26 |
| 2013 | -0.01 | -0.05 | -0.31 | -1.65 | -2.15 | -0.05 | -0.31 |
| 2014 | -0.05 | 0.30 | 0.05 | -0.89 | -1.46 | 0.30 | 0.05 |
| 2015 | -0.70 | -0.34 | -0.48 | n/a | n/a | -0.34 | -0.48 |
| 2016 | -0.49 | 1.36 | 1.25 | n/a | n/a | 1.36 | 1.25 |
| 2017 | 0.45 | 0.81 | 0.73 | n/a | n/a | 0.81 | 0.73 |
| 2018 | 0.07 | -0.11 | -0.30 | 0.82 | 0.21 | -0.11 | -0.30 |
| 2019 | -0.57 | -0.74 | -0.83 | n/a | n/a | -0.74 | -0.83 |
| 2020 | 0.01 | 0.50 | 0.42 | n/a | n/a | 0.50 | 0.42 |
| 2021 | 0.52 | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.33

- Top 1% of name-days: 89% of the gross P&L (35% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 2.00% against 1.88%).
- Against the market: long side -3.18% a year (Sharpe -0.66), short side 5.08% (Sharpe 1.04; positive = its names lagged the market); long share -167%. Raw: long 0.38%, short 1.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.19% | 0.38 | 0.09 |
| mid | 39% | 0.74% | 0.23 | 0.15 |
| high | -3% | -0.06% | -0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APC@2004-01-02 | APC | 0.962% | 51.3% | 747 |
| FCAU@2014-10-13 | FCAU | -0.653% | -34.8% | 491 |
| CNP@2004-01-02 | CNP | 0.636% | 33.9% | 45 |
| AA@2016-11-01 | AA | -0.543% | -29.0% | 120 |
| VNTR@2017-08-03 | VNTR | 0.494% | 26.4% | 55 |
| ACXM@2004-01-02 | RAMP | 0.454% | 24.2% | 264 |
| OXY@2004-01-02 | OXY | -0.436% | -23.3% | 565 |
| MACK@2012-03-29 | MACK | -0.417% | -22.2% | 28 |
| VRX@2004-01-02 | BHC | 0.398% | 21.2% | 1036 |
| CLR@2007-05-15 | CLR | 0.390% | 20.8% | 337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | CNP@2004-01-02 | CNP | -0.22288 | -19.7% | 4.4002% | 23.5% |  |
| 2020-03-09 | CNP@2004-01-02 | CNP | -0.26126 | -16.3% | 4.2674% | 22.8% |  |
| 2020-03-17 | CNP@2004-01-02 | CNP | -0.22073 | 17.4% | -3.8381% | -20.5% |  |
| 2020-03-17 | NI@2004-01-02 | NI | 0.22073 | 17.3% | 3.8265% | 20.4% |  |
| 2020-03-16 | NI@2004-01-02 | NI | 0.22288 | -16.8% | -3.7530% | -20.0% |  |
| 2016-06-07 | BIIB@2004-01-02 | BIIB | -0.27007 | -12.8% | 3.4457% | 18.4% |  |
| 2020-03-12 | CNP@2004-01-02 | CNP | -0.21710 | -15.8% | 3.4298% | 18.3% |  |
| 2020-03-18 | CNP@2004-01-02 | CNP | -0.22401 | -14.9% | 3.3333% | 17.8% |  |
| 2016-08-09 | ENDP@2004-01-02 | ENDP | 0.13250 | 21.8% | 2.8919% | 15.4% |  |
| 2017-08-09 | ODP@2004-01-02 | ODP | 0.11071 | -25.9% | -2.8628% | -15.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 187%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -0.60% against -0.60%).
- Against the market: long side -0.60% a year (Sharpe -0.48), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 0.37%, short -0.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.43% | -0.42 | 0.01 |
| mid | 62% | -0.38% | -0.25 | 0.01 |
| high | -34% | 0.21% | 0.20 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRC@2006-08-29 | MHR | -0.263% | 43.7% | 3 |
| CSIQ@2006-11-09 | CSIQ | -0.259% | 43.0% | 9 |
| NAT@2004-01-02 | NAT | -0.174% | 28.9% | 6 |
| ALNY@2004-05-28 | ALNY | -0.169% | 28.0% | 5 |
| JPM@2004-01-02 | JPM | -0.151% | 25.1% | 15 |
| PXD@2004-01-02 | PXD | 0.140% | -23.2% | 2 |
| ALLT@2006-11-16 | ALLT | -0.137% | 22.7% | 9 |
| SPN@2004-01-02 | SPN | -0.121% | 20.1% | 3 |
| BBG@2004-12-10 | BBG | 0.118% | -19.6% | 5 |
| AWAY@2011-06-29 | AWAY | -0.109% | 18.2% | 4 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | -0.11605 | 20.6% | -2.3913% | 39.7% |  |
| 2014-10-15 | PRC@2006-08-29 | MHR | -0.11432 | 14.1% | -1.6085% | 26.7% |  |
| 2013-11-11 | NAT@2004-01-02 | NAT | -0.19665 | 7.4% | -1.4463% | 24.0% |  |
| 2012-11-06 | SYNA@2004-01-02 | SYNA | 0.18902 | 7.0% | 1.3241% | -22.0% |  |
| 2013-06-06 | ALKS@2004-01-02 | ALKS | -0.19576 | 6.4% | -1.2545% | 20.8% |  |
| 2014-10-16 | PRC@2006-08-29 | MHR | -0.11771 | 9.9% | -1.1667% | 19.4% |  |
| 2013-06-28 | SZYM@2011-05-27 | SZYM | -0.19737 | 5.5% | -1.0836% | 18.0% |  |
| 2013-07-12 | PCYC@2004-01-02 | PCYC | 0.17048 | 6.2% | 1.0642% | -17.7% |  |
| 2014-10-15 | PXD@2004-01-02 | PXD | 0.23269 | 4.1% | 0.9603% | -16.0% |  |
| 2013-07-08 | SZYM@2011-05-27 | SZYM | -0.18806 | -4.7% | 0.8818% | -14.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.03 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **76,498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
