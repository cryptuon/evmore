---
title: "Understanding Crypto Halving: Why Bitcoin's Supply Shrinks"
description: "Crypto halving cuts mining rewards in half at set intervals, reducing new supply over time. Bitcoin has halved four times. Here is how the mechanism works and what it does and does not do."
date: 2026-03-18
author: "Cryptuon Research contributors"
tags: [halving, bitcoin, tokenomics, supply, mining rewards]
seoKeywords: ["crypto halving explained", "Bitcoin halving", "halving schedule", "EVMORE halving"]
comparison: false
draft: false
---

## What Is a Halving?

A halving (sometimes called a "halvening") is a programmatic reduction in the rate at which new cryptocurrency is created. At predetermined intervals, the block reward paid to miners is cut in half. This means that miners receive 50% fewer coins for the same amount of work, and the rate of new supply entering circulation drops accordingly.

Halving is one of the most important concepts in cryptocurrency economics. It creates a predictable, declining supply schedule that stands in stark contrast to fiat currencies, where central banks can increase the money supply at will. For anyone studying proof-of-work systems, halving is the mechanism that turns an open-ended issuance schedule into a capped one.

## How Bitcoin's Halving Works

Bitcoin's halving is written into the protocol's source code and cannot be changed without consensus from the entire network. The rules are simple:

- The initial block reward was **50 BTC** per block
- Every **210,000 blocks** (approximately 4 years), the reward is cut in half
- This continues until the reward reaches zero, which will happen around the year **2140**
- The maximum supply is capped at **21 million BTC**

The halving schedule means that Bitcoin's monetary policy is entirely predictable. Anyone can calculate exactly how many bitcoins will exist at any point in the future. This predictability is a feature, not a limitation. Anyone can reason about the long-term supply without trusting an issuer.

### Bitcoin's Supply Curve

Bitcoin's supply follows a logarithmic curve that approaches but never reaches 21 million:

```
Year 0-4:    50 BTC/block    ~10.5 million BTC created
Year 4-8:    25 BTC/block    ~5.25 million BTC created
Year 8-12:   12.5 BTC/block  ~2.625 million BTC created
Year 12-16:  6.25 BTC/block  ~1.3125 million BTC created
Year 16-20:  3.125 BTC/block ~0.656 million BTC created
...and so on, halving approximately every 4 years
```

By the time Bitcoin reaches its fourth halving, over 93% of all bitcoins that will ever exist have already been mined. Each subsequent halving has a diminishing absolute impact on supply, but the percentage reduction in new issuance remains constant at 50%.

## A Complete History of Bitcoin Halvings

### The First Halving: November 28, 2012

**Block:** 210,000
**Reward change:** 50 BTC to 25 BTC

The first halving occurred when Bitcoin was still a niche technology known primarily to cryptographers and early adopters. The total network hash rate was a fraction of what it is today, and mining could still be done with consumer GPUs.

### The Second Halving: July 9, 2016

**Block:** 420,000
**Reward change:** 25 BTC to 12.5 BTC

By the second halving, ASIC miners had replaced GPUs, and mining had become a professionalized industry. The event was widely anticipated and closely watched, which made it a useful test of whether a scheduled supply change could pass without disrupting the network. It did: blocks kept coming, and difficulty adjusted as expected.

### The Third Halving: May 11, 2020

**Block:** 630,000
**Reward change:** 12.5 BTC to 6.25 BTC

The third halving occurred during the COVID-19 pandemic. Hash rate dipped in the weeks after the event as older machines were switched off, then recovered as difficulty adjusted downward, which is exactly the self-correcting behaviour the protocol was designed for.

### The Fourth Halving: April 20, 2024

**Block:** 840,000
**Reward change:** 6.25 BTC to 3.125 BTC

The fourth halving brought the block reward to 3.125 BTC. By this point more than 93% of all bitcoin that will ever exist had already been mined, so each further halving changes new issuance by a smaller absolute amount.

## What Halvings Do and Do Not Do

A halving changes exactly one thing: the rate at which new coins are created. Everything else people attribute to halvings is a claim about markets, and markets depend on demand, regulation, sentiment and many other factors that no protocol controls. This article makes no claims about prices.

What a halving reliably does:

- **Cuts new issuance by 50%.** Before the fourth halving, miners produced approximately 900 new BTC per day. After, they produce approximately 450.
- **Tests the difficulty adjustment.** Miners whose costs now exceed their rewards switch off, hash rate falls, and the difficulty retarget brings block times back to target.
- **Shifts miner incentives toward fees.** As the subsidy shrinks, transaction fees make up a larger share of what miners receive.

## Impact on Miners

Halvings are significant events for miners. Overnight, the block subsidy drops by 50%. The immediate consequences include:

### Short-Term Adjustment

- **Marginal miners shut down.** Miners with the highest electricity costs or oldest hardware stop mining.
- **Hash rate temporarily declines.** As those miners exit, the network hash rate typically drops in the weeks following a halving.
- **Difficulty adjusts downward.** The reduced hash rate triggers difficulty reductions, making mining easier for remaining participants.

### Long-Term Adaptation

- **Efficient miners continue.** Those with the cheapest electricity and newest hardware keep operating.
- **Hardware efficiency improves.** The pressure to keep costs down drives more efficient mining equipment.
- **Transaction fees become more important.** As block rewards shrink, transaction fees become a larger share of what miners receive.

## Halving Beyond Bitcoin

Bitcoin popularized the halving mechanism, but many other cryptocurrencies have adopted similar supply reduction schedules.

### Litecoin

Litecoin halves every 840,000 blocks (approximately every 4 years). Its block reward started at 50 LTC and has been halved multiple times, most recently in August 2023.

### Bitcoin Cash and Bitcoin SV

As Bitcoin forks, these chains inherited Bitcoin's halving schedule and maintain the same 210,000-block interval.

### ERC-20 Proof-of-Work Tokens

A newer category of halving-equipped tokens is written as smart contracts. These tokens implement halving schedules in their contract code, reducing mining rewards at predetermined block or time intervals.

EVMORE is an experimental research example. Its Vyper contract (`EvmoreToken.vy`) implements a 21 million supply cap and a reward that starts at 50 EVMORE and halves every 210,000 mined blocks. Because a block can be mined at most once every 10 minutes, each era lasts at least about 4 years.

> **Status:** EVMORE is a testnet research demo with no value. It is not deployed to mainnet and today runs only on local networks; a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). Any mainnet deployment would happen only by community consensus. The contracts have no third-party audit, and the owner keeps significant powers until they are renounced ([#2](https://github.com/cryptuon/evmore/issues/2)).

What makes the design interesting to study is the combination of:

- **Fixed 21M supply cap** checked on every mint
- **Programmatic halving** reducing mining rewards over time
- **Smart contract enforcement** so the schedule is readable in the source and checked by the EVM

This shows a different way to enforce a halving. Bitcoin's halving is enforced by node software that the community voluntarily runs. A smart contract's halving is enforced by the EVM wherever the contract is deployed, as long as its owner powers are removed.

## Supply Schedules Compared

### The Disinflationary Model

Bitcoin (and tokens that follow its model) are not deflationary in the strict sense. New coins are still being created; they are simply created at a decreasing rate. The technical term is **disinflationary**: the issuance rate decreases over time.

Bitcoin's current annual issuance rate (new supply as a percentage of existing supply) is approximately 0.85% following the April 2024 halving, and will drop below 0.5% after the next halving (expected around 2028).

| Asset | Annual New Supply Rate (approx.) |
|-------|--------------------------------|
| U.S. Dollar (M2) | 4-7% (varies by year) |
| Gold | 1.5-2% |
| Bitcoin (2024-2028) | ~0.85% |
| Bitcoin (2028-2032) | ~0.4% |
| Bitcoin (2032-2036) | ~0.2% |

A low issuance rate describes supply only. It says nothing about whether an asset has, keeps or gains value.

### Network Security Implications

A common concern is whether declining block rewards will eventually undermine network security. If miners receive fewer coins per block, will enough miners continue operating to keep the network secure?

For Bitcoin, the answer depends on transaction fees. As block rewards shrink toward zero, transaction fees must make up the difference.

For contract-based PoW tokens like EVMORE, the question is different. The token's transactions are secured by the host chain's own consensus. The mining mechanism decides who receives newly issued tokens; it is about distribution, not about securing a standalone network.

## How to Study Halving Events

- **Track upcoming halvings** using block explorer countdown tools
- **Compare halving schedules** across different cryptocurrencies
- **Watch hash rate and difficulty** around a halving to see the retarget at work
- **Read the source code** to verify halving parameters yourself. For EVMORE, `INITIAL_REWARD`, `HALVING_BLOCKS` and `MAX_SUPPLY` are public constants in `contracts/EvmoreToken.vy`.

## Common Misconceptions About Halving

**"Halving causes the price to go up."** Halving reduces supply growth. It does not control demand, and nothing about the mechanism guarantees any price outcome.

**"After all coins are mined, the network dies."** Bitcoin will not finish mining until approximately 2140. The last halvings reduce the block reward by tiny fractions of a coin, making the transition gradual, and fees are expected to carry miner incentives long before then.

**"All halvings are the same."** Each halving occurs in a different context: different hardware, different hash rate, different fee levels. Context matters.

## The Bigger Picture: Programmatic Monetary Policy

Halving represents something philosophically significant: monetary policy governed by code rather than committee decisions. No board decides when to reduce Bitcoin's issuance rate. The rules were set at the beginning, and they execute automatically, block after block.

Whether human judgment or mathematical rules produce better monetary outcomes is ultimately a values question. Programmable supply schedules make it possible to test the rules-based approach in the open.

## Conclusion

Halving is the mechanism that gives proof-of-work systems a capped, predictable supply. By reducing new issuance at fixed intervals, it makes the total supply knowable in advance.

Bitcoin's four halvings show that a scheduled supply change can run for more than a decade without central coordination. Research projects like EVMORE bring the same schedule to smart contracts so it can be studied, tested and forked. EVMORE's token remains a testnet demo with no value.

Whether you are a miner, a developer or simply someone trying to understand how cryptocurrency supply works, halving is worth understanding deeply.
