# r2_ea71_runup_reversal_into_release__lb1_1530

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 1 ending at 15:30 of t (the partial day t only), W(2), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.41 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 24% / 1% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -2.99 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 17.9% |
| cost-model cost a year | 10.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.48% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.54 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.26 | 0.32 |
| residual Sharpe after momentum and reversal | 0.41 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.56 |
| rank IC x 100 | 0.27 | 0.30 |
| IC t-stat | 2.79 | 2.73 |
| P&L t-stat, gross, unsmoothed | 0.89 | 1.05 |
| Sharpe, gross, best-net half-life | 0.54 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.18 |
| best-net half-life | 5 | 10 |
| style R² | 0.11 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.54 | **0.41** | -0.05 | 0.17 | 0.06 |
| unsmoothed (h0) | 0.26 | 0.25 | 0.04 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.12 | 0.03 | -0.05 | 0.01 | 0.06 | -0.04 | -0.29 | 0.02 | -0.12 | 0.05 | 0.07 | 0.01 | 0.07 | -0.02 | 0.11 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.26 | -4.90% | 6.48% | 51.4% |
| 2 | -0.35 | 0.38 | -1.57% | 3.17% | 25.2% |
| 5 | -0.32 | 0.54 | -0.88% | 2.25% | 17.9% |
| 10 | -0.33 | 0.50 | -0.86% | 2.00% | 15.9% |
| 20 | -0.52 | 0.02 | -1.02% | 0.87% | 6.9% |
| 40 | -0.75 | -0.32 | -1.32% | 0.56% | 4.4% |
| 60 | -0.80 | -0.40 | -1.40% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.16 | 0.00 | 0.11 | -0.13 | -0.03 | -0.06 | 0.11 | -0.02 | 0.02 | 0.07 | 0.05 | 0.02 | 0.15 | -0.16 | -0.05 | 0.08 | -0.08 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.25 | 0.20 | -0.99 | -1.08 | -2.42 | 0.20 | -0.99 |
| 2015 | 0.40 | -0.48 | -1.70 | -0.12 | -1.40 | -0.48 | -1.70 |
| 2016 | 0.56 | 0.92 | -0.11 | 0.88 | -0.36 | 0.92 | -0.11 |
| 2017 | 0.06 | 0.46 | -0.96 | 0.22 | -1.13 | 0.46 | -0.96 |
| 2018 | 0.28 | 0.34 | -0.68 | 0.59 | -0.46 | 0.34 | -0.68 |
| 2019 | 0.04 | -0.05 | -1.03 | -0.76 | -1.86 | -0.05 | -1.03 |
| 2020 | 0.47 | 1.77 | 1.10 | 0.93 | -0.07 | 1.77 | 1.10 |
| 2021 | -0.00 | 0.66 | -0.30 | 0.63 | -0.54 | 0.66 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.54

- Top 1% of name-days: 53% of the gross P&L (24% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.62% against 1.50%).
- Against the market: long side 1.01% a year (Sharpe 0.44), short side 0.48% (Sharpe 0.21; positive = its names lagged the market); long share 68%. Raw: long 4.23%, short -2.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.21% | -0.13 | 0.16 |
| mid | 81% | 1.22% | 0.83 | 0.17 |
| high | 33% | 0.49% | 0.33 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLK@2004-01-02 | BLK | 0.130% | 8.7% | 807 |
| PLXS@2004-01-02 | PLXS | 0.122% | 8.2% | 1015 |
| UNH@2004-01-02 | UNH | 0.113% | 7.5% | 972 |
| APHA@2018-11-02 | APHA | -0.113% | -7.5% | 48 |
| HBHC@2004-01-02 | HWC | -0.110% | -7.3% | 880 |
| ABER@2004-01-02 | DDC | -0.109% | -7.3% | 82 |
| EGBN@2004-01-02 | EGBN | -0.098% | -6.5% | 891 |
| URI@2004-01-02 | URI | 0.086% | 5.7% | 978 |
| STMP@2004-01-02 | STMP | -0.082% | -5.5% | 467 |
| RF@2004-01-02 | RF | 0.081% | 5.4% | 1185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-14 | ABER@2004-01-02 | DDC | 0.11392 | -8.5% | -0.9728% | -6.5% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.04546 | 21.1% | -0.9592% | -6.4% |  |
| 2015-10-14 | CPHD@2004-01-02 | CPHD | 0.04226 | -21.6% | -0.9134% | -6.1% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | -0.03446 | 23.1% | -0.7962% | -5.3% |  |
| 2020-04-17 | LLNW@2007-06-08 | LLNW | -0.04854 | -13.6% | 0.6613% | 4.4% |  |
| 2021-04-16 | STT@2004-01-02 | STT | -0.08169 | -7.0% | 0.5741% | 3.8% |  |
| 2017-01-17 | AMD@2004-01-02 | AMD | 0.07688 | -7.2% | -0.5522% | -3.7% |  |
| 2019-10-15 | UNH@2004-01-02 | UNH | 0.06767 | 8.2% | 0.5522% | 3.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00986 | -54.0% | -0.5327% | -3.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00786 | 65.5% | -0.5147% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -36% of the gross P&L (23% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 2.31% against 1.67%).
- Against the market: long side -0.40% a year (Sharpe -0.09), short side 2.07% (Sharpe 0.42; positive = its names lagged the market); long share -24%. Raw: long 1.79%, short -0.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.42% | 0.10 | 0.10 |
| mid | 47% | 0.78% | 0.23 | 0.11 |
| high | 28% | 0.46% | 0.14 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| URBN@2004-01-02 | URBN | -0.414% | -24.9% | 49 |
| NMBL@2013-12-13 | NMBL | -0.387% | -23.2% | 17 |
| VRAY@2016-03-31 | VRAY | -0.378% | -22.7% | 8 |
| MYGN@2004-01-02 | MYGN | -0.315% | -18.9% | 89 |
| XONE@2013-02-07 | XONE | 0.280% | 16.8% | 22 |
| KRNT@2015-04-02 | KRNT | -0.279% | -16.8% | 29 |
| AEOS@2004-01-02 | AEO | 0.279% | 16.8% | 23 |
| ECPG@2004-01-02 | ECPG | 0.276% | 16.6% | 66 |
| NVAX@2004-01-02 | NVAX | -0.276% | -16.6% | 13 |
| CODX@2017-07-12 | CODX | 0.262% | 15.7% | 9 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-07 | NMBL@2013-12-13 | NMBL | -0.08586 | 46.3% | -3.9733% | -23.9% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | 0.06819 | 45.1% | 3.0779% | 18.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.05083 | -54.0% | -2.7450% | -16.5% |  |
| 2017-05-17 | RRGB@2004-01-02 | RRGB | 0.10815 | 23.1% | 2.4987% | 15.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.03936 | 62.5% | -2.4614% | -14.8% |  |
| 2018-05-24 | LXFT@2013-06-26 | LXFT | -0.09748 | -24.4% | 2.3805% | 14.3% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.06822 | 33.8% | -2.3057% | -13.9% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.04776 | 47.2% | -2.2551% | -13.5% |  |
| 2020-05-13 | VREX@2017-01-30 | VREX | -0.06749 | -32.6% | 2.2008% | 13.2% |  |
| 2018-05-25 | FL@2004-01-02 | FL | -0.10408 | 20.2% | -2.0977% | -12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.34 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **68,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
