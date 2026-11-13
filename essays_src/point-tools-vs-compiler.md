---
title: "Point tools vs. compiler: where manufacturing-AI money is going"
description: "Six venture financings and two corporate moves mapped to the manufacturing step each one funds, and the four-part compiler test nobody has passed yet."
status: draft
---

# Point tools vs. compiler: where manufacturing-AI money is going

*Six venture financings, two corporate moves, and a test nobody has passed*

On October 20, CNBC reported that Arda had raised $230 million at a $1.5 billion valuation. Accel, which co-led, counts that $230 million as total funding, seed plus Series A. Arda was founded by Bob McGrew, OpenAI's former research chief, and its software helps engineers re-program assembly lines when a design changes.

Two days later Tractian announced a $130 million Series D at a $1.4 billion valuation, led by Sapphire Ventures and co-led by M&G's Catalyst. Tractian puts vibration and ultrasound sensors on machines and uses AI to diagnose failures and recommend a plan of action. In September, Fortune reported CADDi's $114 million Series D at a $1.2 billion valuation, for AI that reads technical drawings for procurement and quoting. TechCrunch reported a $20 million raise for CloudNC, which makes CAM Assist, an AI plug-in for CNC programming, and had just announced Quote Agent. On October 28, Foundry Robotics announced a $100 million Series A led by Marlinspike Partners. It runs AI-powered robotic assembly cells, with software it calls FoundryOS, in a 130,000-square-foot factory in Emeryville, California, and sells assembly as a service. A year earlier, in September 2025, Divergent Technologies closed a $290 million Series E at a $2.3 billion valuation, led by Rochefort Asset Management ($250 million equity, $40 million debt).

I put these on one page because I wanted to see which step of manufacturing each check pays for. Most of them pay for one step. Little of it pays for the whole path from a person saying what they need to a finished part in their hands.

## The map

CADDi sits at procurement and quoting: read the print, price the part, find a supplier. CloudNC sits at CAM programming, and with Quote Agent it moves into the shop's quoting desk, helping a machine shop judge the cost and risk of a new job. Arda sits at changeover, when a design change means the line has to be re-programmed. Foundry Robotics sits at assembly. Tractian sits at maintenance.

Two more moves fund layers under those steps. KDDI and its AI subsidiary ELYZA launched ELYZA Robotics, operating since October 1 and announced October 27. The KDDI Group plans JPY 30 billion of R&D through fiscal 2030, aims to put more than 1,000 robots into real workplaces by then, and will build robot foundation models (vision-language and vision-language-action). That is a corporate R&D plan, and it funds robot labor. On October 13, OMRON agreed to acquire OnLogic, an industrial computer maker, for $675 million, with closing expected around January 2027 subject to regulatory approval. OMRON calls it a growth investment in its industrial automation business. That one funds compute at the edge of the line.

By my count, the six venture financings add up to $884 million. I left the yen plan and the acquisition out of that sum on purpose, because adding them would mix three kinds of money.

## The numbers

| Company | What it funds (one step) | Amount | Date | Type | Source |
|---|---|---|---|---|---|
| Divergent Technologies | Design, print and assembly chain, inside one process family | $290M Series E at $2.3B ($250M equity, $40M debt) | Sept 15, 2025 | Venture round | [PR Newswire](https://www.prnewswire.com/news-releases/divergent-announces-290-million-series-e-to-scale-digital-manufacturing-platform-and-meet-growing-us-defense-production-demand-302555989.html) |
| Arda | Line re-programming at changeover | $230M total (seed + Series A) at $1.5B | Oct 20, 2026 | Venture financing | [CNBC](https://www.cnbc.com/2026/10/20/ex-openai-executive-builds-1point5-billion-ai-manufacturing-startup-arda.html); [Accel](https://www.accel.com/news/our-investment-in-arda) |
| Tractian | Maintenance | $130M Series D at $1.4B | Oct 22, 2026 | Venture round | [PR Newswire](https://www.prnewswire.com/news-releases/tractians-130m-series-d-values-the-company-at-1-4b-to-scale-physical-ai-for-asset-heavy-industries-302917313.html) |
| CADDi | Procurement and quoting from drawings | $114M Series D at $1.2B | Sept 15, 2026 | Venture round | [Fortune](https://fortune.com/2026/09/15/caddi-manufacturing-startup-valuation-funding-round-series-d-exclusive/) |
| Foundry Robotics | Assembly | $100M Series A | Oct 28, 2026 | Venture round | [Business Wire](https://www.businesswire.com/news/home/20261028508802/en/Foundry-Robotics-Raises-%24100-Million-Series-A-to-Build-Americas-First-Autonomous-Factory-for-Assembly) |
| CloudNC | CAM programming and shop quoting | $20M | Sept 8, 2026 (reported) | Venture financing | [TechCrunch](https://techcrunch.com/2026/09/08/cloudnc-raises-20m-to-automate-manufacturings-most-pressing-bottlenecks/) |
| KDDI (ELYZA Robotics) | Robot labor | JPY 30B R&D planned through FY2030 | Oct 27, 2026 (operating since Oct 1) | Corporate R&D plan | [KDDI newsroom](https://newsroom.kddi.com/news/detail/kddi_nr-1209_4783.html) |
| OMRON | Edge compute (OnLogic) | $675M | Oct 13, 2026 (close expected ~Jan 2027) | Acquisition agreement | [OMRON](https://industrial.omron.eu/en/news-discover/news/omron-signs-agreement-to-acquire-onlogic); [CNA](https://www.channelnewsasia.com/business/japans-omron-buy-us-industrial-pc-firm-onlogic-675-million-in-physical-ai-push-6454536) |
| Atomic Machines | A compiler claim, for micro machines in its own process | $250M total raised | Stated Oct 13, 2026 | Total raised, per CEO on TBPN | [TBPN transcript](https://www.tbpndigest.com/story/2026-10-13/atomic-machines-emerges-from-6-years-of-stealth-with-250m-raised-to-build-matter-compilers-for-micro-machines/transcript) |

Sum shown on the page: the six venture financings (Divergent, Arda, Tractian, CADDi, Foundry Robotics, CloudNC) total $884M. KDDI, OMRON and Atomic Machines are excluded from the sum.
## Why money prefers a point tool

A point tool applies AI to one step. I'd make the same bet on the same evidence. The buyer is obvious: the maintenance manager, the sourcing lead, the shop owner who counts programming hours. There's one number to move, whether that's uptime, quote turnaround or programming time. And you can test it against last week's jobs.

These companies found real pain at a real step, and investors have put serious money behind them.

## The compiler side

Software solved this kind of split decades ago. Nobody buys a register allocator and calls it a compiler. A compiler takes what a person means and produces something a machine can run, with checks at each stage. Generative Manufacturing (GenM) is my name for the manufacturing version of that job. I'm the founder of Edgeware, and this is the side I work on, so here is the standard I hold it to.

A company on the compiler side would have to show four things, running on real work:

- Intent in. A person states what they need (a part, an assembly, a machine) without first turning it into a drawing or a process plan.
- Process out. The system produces the operations, machines, tools and sequence.
- A verified path, fulfilled. Each step is checked against engineering constraints, and the part actually gets made, by the system or under its guarantee.
- Learning. What happened on job N changes the plan for job N+1.

I don't know of any company that has shown all four, and that includes everyone working on GenM, me included. I use the closed loop as a test that nobody, GenM included, can claim to pass yet.

Seen from the compiler side, point tools look like passes it will need to call. A quoting engine is a cost-model pass and CAM Assist is a toolpath pass, while Tractian's diagnosis works like a runtime check and Arda's line re-programming looks like a scheduling pass. Investors are paying well for the passes. Almost nobody is paying for the loop that would run them in order.

## The nearest cases

Divergent comes closest on this list. Its DAPS platform links design software, metal additive manufacturing and fixtureless robotic assembly in one chain. That's hard to build and I respect it. It also stays inside one process family: Divergent's own printed and assembled structures. Arbitrary intent in, any fulfilled part out, is a bigger claim, and Divergent doesn't make it.

Atomic Machines uses the word itself. Its CEO, Jeff Holden, said on TBPN on October 13 that the company had come out of six years of stealth with $250 million raised, to build what it calls a Matter Compiler that turns digital code into working micro machines. So the compiler idea is already in the market. Holden's scope is micro machines made in Atomic's own process. For both companies the open question is the same: does that boundary widen over time, or is it where they stop?

## What I'm watching next

- Point tools growing into their neighbors. At IMTS 2026, David Priev, CEO of LimitlessCNC, presented a session on one system that generates CAM toolpaths, creates CMM inspection programs and evaluates manufacturability. I only have the session description, with no customer or funding data. Still, programming and inspection sharing one system is the direction I'd expect first.
- Robot labor you can buy. If ELYZA Robotics and others make general robot work purchasable, the fulfillment stage of the loop gets cheaper to attempt.
- Compute on the line. OMRON's own framing is more computing power at the industrial edge, next to real-time control. A compiler will need somewhere close to the machine to run its checks.
- Anyone publishing results against the four-part test, even for one stage. I'd read that first.

The money in 2025 and 2026 has been buying steps: quoting, procurement, programming, changeover, assembly, maintenance, robot labor, edge compute. I think that's a sensible way to spend it. The loop that starts with a person's intent and ends with a verified part in hand is still unfunded at any real scale, and nobody has shown it working, including me. Next time a founder tells you they're building the compiler, ask which of the four they can show today.

Sources:


- Arda, CNBC, Oct 20, 2026: https://www.cnbc.com/2026/10/20/ex-openai-executive-builds-1point5-billion-ai-manufacturing-startup-arda.html
- Arda, Accel ($230M total, seed plus Series A): https://www.accel.com/news/our-investment-in-arda
- Tractian, PR Newswire, Oct 22, 2026: https://www.prnewswire.com/news-releases/tractians-130m-series-d-values-the-company-at-1-4b-to-scale-physical-ai-for-asset-heavy-industries-302917313.html
- CADDi, Fortune, Sept 15, 2026: https://fortune.com/2026/09/15/caddi-manufacturing-startup-valuation-funding-round-series-d-exclusive/
- CloudNC, TechCrunch, Sept 8, 2026: https://techcrunch.com/2026/09/08/cloudnc-raises-20m-to-automate-manufacturings-most-pressing-bottlenecks/
- Foundry Robotics, Business Wire, Oct 28, 2026: https://www.businesswire.com/news/home/20261028508802/en/Foundry-Robotics-Raises-%24100-Million-Series-A-to-Build-Americas-First-Autonomous-Factory-for-Assembly
- Divergent, PR Newswire, Sept 15, 2025: https://www.prnewswire.com/news-releases/divergent-announces-290-million-series-e-to-scale-digital-manufacturing-platform-and-meet-growing-us-defense-production-demand-302555989.html
- KDDI / ELYZA Robotics, KDDI newsroom, Oct 27, 2026: https://newsroom.kddi.com/news/detail/kddi_nr-1209_4783.html
- OMRON, release, Oct 13, 2026: https://industrial.omron.eu/en/news-discover/news/omron-signs-agreement-to-acquire-onlogic
- OMRON, $675 million, CNA (Reuters): https://www.channelnewsasia.com/business/japans-omron-buy-us-industrial-pc-firm-onlogic-675-million-in-physical-ai-push-6454536
- Atomic Machines, TBPN, Oct 13, 2026 (auto-generated transcript): https://www.tbpndigest.com/story/2026-10-13/atomic-machines-emerges-from-6-years-of-stealth-with-250m-raised-to-build-matter-compilers-for-micro-machines/transcript
- LimitlessCNC, IMTS 2026 session page: https://www.aerospacemanufacturinganddesign.com/news/imts-2026-conference-the-first-ai-machinist-automating-cnc-cmm-and-dfm-end-to-end/

Reference page: https://whatisgenm.com
Generative Manufacturing (GenM) is the manufacturing paradigm in which AI compiles human intent into fulfillable physical outcomes, so the demand side speaks in intent and verified engineering paths make good on it.
