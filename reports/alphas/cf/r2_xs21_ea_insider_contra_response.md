# r2_xs21_ea_insider_contra_response

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); contra buys (R < 0) x = ln(1 + bps of mcap) (1 + |EAR2| / sigma63 / 3); abnormal sales (IS_15 above its seasonal mean) after R > 0, x = -ln(1 + bps) / 2; DEC(x, 40) summed over owners (catalogue (b)).

Family XS, catalogue idea XS21; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.08 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 184% / 15% / 4% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0035 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.73% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.56 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.20 | 0.15 |
| residual Sharpe after momentum and reversal | 1.08 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.56 |
| rank IC x 100 | 0.19 | -0.45 |
| IC t-stat | 0.68 | -1.69 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.23 |
| Sharpe, gross, best-net half-life | 0.65 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.30 |
| best-net half-life | 60 | 20 |
| style R² | 0.63 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **1.08** | -0.30 | -0.02 | 0.44 |
| unsmoothed (h0) | 0.20 | 0.37 | -0.24 | 0.03 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.09 | -0.14 | -0.13 | 0.01 | 0.20 | -0.60 | -0.05 | -0.22 | -0.19 | 0.32 | 0.36 | 0.02 | 0.27 | -0.24 | 0.63 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.20 | -1.30% | 1.52% | 12.1% |
| 2 | -0.15 | 0.41 | -0.34% | 1.05% | 8.4% |
| 5 | 0.16 | 0.60 | 0.37% | 0.79% | 6.3% |
| 10 | 0.22 | 0.59 | 0.52% | 0.61% | 4.9% |
| 20 | 0.30 | 0.62 | 0.70% | 0.50% | 3.9% |
| 40 | 0.34 | 0.63 | 0.80% | 0.42% | 3.3% |
| 60 | 0.37 | 0.65 | 0.85% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.24 | 0.45 | 0.46 | 0.52 | 0.45 | 0.37 | 0.29 | 0.21 | 0.33 | 0.35 | 0.36 | 0.29 | 0.27 | 0.32 | 0.29 | 0.40 | 0.42 | 0.36 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.09 | 2.11 | 1.84 | 1.08 | 0.31 | 2.11 | 1.84 |
| 2023 | 0.47 | -1.01 | -1.29 | -0.79 | -1.55 | -1.01 | -1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: 184% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.46% against 1.49%).
- Against the market: long side 0.78% a year (Sharpe 0.63), short side 0.73% (Sharpe 0.45; positive = its names lagged the market); long share 52%. Raw: long 1.68%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.39% | -0.36 | 0.31 |
| mid | 89% | 1.32% | 1.18 | 0.32 |
| high | 38% | 0.56% | 0.46 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CENX@2004-01-02 | CENX | 0.168% | 11.3% | 480 |
| ELF@2016-09-22 | ELF | -0.147% | -9.9% | 501 |
| SGFY@2021-02-11 |  | 0.145% | 9.8% | 231 |
| VICR@2004-01-02 | VICR | 0.133% | 8.9% | 501 |
| UPST@2020-12-16 | UPST | -0.128% | -8.6% | 501 |
| FLWS@2004-01-02 | FLWS | 0.121% | 8.1% | 501 |
| EHTH@2006-10-13 | EHTH | -0.118% | -8.0% | 189 |
| SMCI@2007-03-29 | SMCI | -0.112% | -7.5% | 376 |
| ACLS@2004-01-02 | ACLS | -0.110% | -7.4% | 501 |
| CTRN@2005-05-18 | CTRN | 0.108% | 7.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00360 | -45.6% | 0.1640% | 5.5% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00134 | 97.0% | -0.1304% | -4.4% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00238 | 50.7% | 0.1205% | 4.1% |  |
| 2022-11-02 | BAND@2017-11-10 | BAND | 0.00259 | 41.6% | 0.1078% | 3.6% |  |
| 2023-08-09 | UPST@2020-12-16 | UPST | -0.00294 | -34.2% | 0.1007% | 3.4% |  |
| 2023-09-13 | AAOI@2013-09-26 | AAOI | -0.00508 | -19.7% | 0.1002% | 3.4% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | 0.00238 | -40.5% | -0.0965% | -3.3% |  |
| 2023-06-12 | KDNY@2020-10-06 | KDNY | -0.00164 | 58.3% | -0.0955% | -3.2% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | -0.00207 | -45.7% | 0.0943% | 3.2% |  |
| 2022-08-18 | CREE@2004-01-02 | WOLF | 0.00295 | 31.9% | 0.0940% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 671% of the gross P&L (24% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.55% against 0.47%).
- Against the market: long side -0.05% a year (Sharpe -0.03), short side 0.55% (Sharpe 0.25; positive = its names lagged the market); long share -10%. Raw: long 0.85%, short -0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -139% | -0.66% | -0.56 | 0.31 |
| mid | 221% | 1.04% | 0.86 | 0.31 |
| high | 18% | 0.09% | 0.06 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | BYON | 0.287% | 60.9% | 501 |
| BBBY@2004-01-02 | BBBY | 0.280% | 59.4% | 190 |
| LOVE@2018-06-27 | LOVE | 0.253% | 53.7% | 501 |
| UPST@2020-12-16 | UPST | -0.236% | -50.1% | 501 |
| CHWY@2019-06-14 | CHWY | -0.226% | -47.8% | 501 |
| FLWS@2004-01-02 | FLWS | 0.216% | 45.7% | 501 |
| AEHR@2004-01-02 | AEHR | -0.206% | -43.6% | 501 |
| CTRN@2005-05-18 | CTRN | 0.197% | 41.8% | 501 |
| CUTR@2004-03-31 | CUTR | -0.195% | -41.4% | 461 |
| ELF@2016-09-22 | ELF | -0.187% | -39.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-08 | BBBY@2004-01-02 | BBBY | 0.00621 | 39.8% | 0.2475% | 26.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00248 | 97.0% | -0.2402% | -25.6% |  |
| 2023-10-26 | EDR@2021-04-29 | EDR | -0.00900 | 25.6% | -0.2306% | -24.6% |  |
| 2022-08-05 | BBBY@2004-01-02 | BBBY | 0.00683 | 32.7% | 0.2231% | 23.8% |  |
| 2022-07-26 | COIN@2021-04-14 | COIN | 0.01030 | -21.1% | -0.2172% | -23.2% |  |
| 2023-10-30 | AEHR@2004-01-02 | AEHR | 0.00985 | -19.8% | -0.1947% | -20.8% |  |
| 2022-02-09 | AVYA@2018-01-17 | AVYA | -0.00828 | -22.1% | 0.1828% | 19.5% |  |
| 2022-04-28 | TDOC@2015-07-01 | TDOC | -0.00368 | -40.2% | 0.1479% | 15.8% |  |
| 2022-05-10 | DFBH@2018-05-24 | AHCO | 0.00471 | 30.0% | 0.1414% | 15.1% |  |
| 2022-10-25 | ASAN@2020-09-30 | ASAN | -0.01187 | 11.2% | -0.1328% | -14.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.32 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **3,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
