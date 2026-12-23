**Sample:** one quote session a month 2012-17 (72 days, ranks by the day's dollars, midday), trade buckets, minute bars. Contemporaneous numbers only, except where a tested result is named.

### Three facts that puzzle me

**1. In small stocks the quote is never late, only the last trade is.** I regressed five-minute changes on SPY's change *in the same five minutes*, when SPY moves 15-30 bp:

| ranks | beta of the quote's midpoint | beta of the last trade |
|---|---|---|
| 1-200 | 1.09 | 1.09 |
| 501-1000 | 1.08 | 1.06 |
| 1001-1500 | 1.10 | 1.04 |
| 1501+ | 1.06 | 0.91 |

The famous lag of small names behind the index is a print that nobody has refreshed. At 09:45+ in ranks 1501+ the last trade is off the midpoint by 21 bp in one case of ten. Cause: quotes are machines, trades are people. So LL7 (untested) is dead before its test, and every lead-lag result in ranks 1001+ carries an artefact of 0.06-0.15 x the index move. *Only the firm-specific part can be late, and only where no machine has a formula for it.*

**2. Two claims on the same company earn nothing, two companies that merely resemble each other earn 10-14.** LL56 (share classes) -0.8 to the close; LL57 tested pairs 10.3, text peers 13.7. My first reading: pay is for the arbitrageur's risk, not for the gap. But I then read LL56's pair list: among the most frequent "twins" are KNGT/SWFT, JCI/TYC, MOLX/MOLAE, TRNX/WMGI: *mergers*, a predecessor and its successor. True twins are about nine a day. And in half hours when only one class has 3x its volume, the other class follows only 41% of its move (median, 250 such moves a year over 0.4%, bad pairs included). The test was of something else.

**3. Our cost model is blind to the name.** Quoted spread over model, per name: the average of its last three monthly samples predicts the next with correlation 0.55 / 0.61 / 0.64 / 0.63 / 0.69 by size group. In ranks 501-1000 the fifth that was tight costs 3.6 bp quoted (3.0 effective), the fifth that was wide 11.2; the model says 4.7 and 7.5. Effective spreads are 20% under the model almost everywhere, 30% where the spread is several cents.

### Things I killed by counting
- **Humans at nickels:** highs of minute bars end in 0 or 5 cents in 17-22% of cases (chance: 20%). No clustering except at .00 in wide names (2.1% against 1%).
- **Tick size as a sort for the evening habit:** FL7 by price and size is 1.6-2.9 in every large cell. The habit doesn't care about the tick.
- **Seconds of the minute, odd lots:** FL84 -0.3 (t -6), FL73 0.2, TS73 -0.2. Real, a tenth of the cost.

### Ideas

**B1. Two worlds pooled to zero.** Net selling that doesn't move the price was tested over all stocks: TS68 0.3, TS67 -0.9. In a stock whose spread is one cent, the price *can't* move until the queue is eaten: the displayed queue leans the same way as the flow (correlation +0.07 to +0.15). In a stock with a spread of several cents the price is free, so a price that stands still means somebody absorbs (queue against flow, -0.10). Same signal, opposite meaning: follow in one-cent names ($12-35, ranks 1-500: spread 3-6), fade in fine names. *Judge:* the tick pilot turned 150-200 of our small names into five-cent names overnight; the sign must turn with them. Kills it: signs don't differ.

**B2. The class nobody trades tells what the order was.** One class of a company has 3x volume and moves, the other has normal volume. Same cash flows, so the difference is an order, not news. If the twin follows by arbitrage, *both* are displaced. Trade the active class against its move, only the part the twin refuses. True twins only. Kills it: too few names; votes and conversions.

**B3. The cost ledger.** Each name carries its own measured spread (median of its last samples, live: from our own quotes). Every fade or follow with 5-8 bp in ranks 201-1000 is traded only in names whose *measured* spread is in the tight third. Not an idea about returns; it cuts 1-2 bp per side from PF23 in 601-1000 (6.0 at 8.4), PF33, PF57. Kills it: tight names also revert less.

**B4. Hit when the price is already there.** In one-cent names fair value moves inside the tick. The sector says fair is at 8.057, quotes are 8.05/8.06: buying at 8.06 costs 0.3 cents, not half. Any signal in names under $20 waits up to ten minutes for that moment. Saves a third of a tick (2-3 bp at $10-15). PF23's "under $20" cell: 5.8 at 9.3.

**B5. The price that refuses to move.** Sector moved over one normal unit, the stock's whole range stays under a quarter of normal. *Volume low:* nobody has looked, follow the sector (PF57 laggards: 4.8, t 8). *Volume high:* somebody absorbs everything at one price; when that ends, the pent-up move comes at once. PF57 mixes both.

**B6. The wall with an address.** In fine-tick stocks the same high to the cent in four or more of the last fifteen minutes, on volume, is one resting seller. First trade through it: he is done. All blind breakouts revert (FL80's placebo -14.7, t -7); this is the only break with a cause.

**B7. We are an odd lot.** $25,000 of a $400 stock is 62 shares. Quoted spread there 6.7-9.8 bp, effective 4.2-6.0, and less for odd lots, which trade inside. All our cheap lists stop at $300. Fades there may cost half of what we charge.

**B8. The pilot as laboratory.** Run each surviving fade on treated against untreated names, before and after October 2016. If gross grows with the tick, fades are pay for bounce, and we should stop believing in them where the tick is wide.