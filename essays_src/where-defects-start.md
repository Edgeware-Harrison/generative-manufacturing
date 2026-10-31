---
title: "Where defects start"
description: "Why a defect found on the inspection bench often starts in the drawing, and a scorecard of four October moves that brought AI closer to the order: what each takes as input and where failure feeds back."
status: draft
---

# Where defects start

CADDi CEO Yushiro Kato started out on the receiving end of other people's drawings. Before CADDi focused on software, he told theCUBE, it ran a marketplace for custom-made parts and was itself liable for quality, cost, and delivery. It ran its own inspection centers, and Kato said he personally deburred a lot of stainless parts.

In the same interview he gave a number I've wanted for weeks. Kato said that in the quality data CADDi captured at those inspection centers, more than 50% of all quality defects came from the quality of drawings and 3D CAD models. He put the cause upstream of manufacturing and of the suppliers.

That's Kato's spoken claim, as CEO, about his own company's data. I'm paraphrasing it from the interview's YouTube auto-captions, which no person has checked against the audio, and I haven't verified the figure myself. I'm still writing about it, because it comes from someone who has stood at the inspection bench, and it points at the same spot I've been pointing at.

## Where the order's language gets lost

Every custom order starts as the requester's intent, in their own words. Someone needs a part that fits a space and carries a load. Before a factory can act on that, somebody has to turn the need into a drawing or a CAD model, and in that translation the order's language gets lost. The person who knew what they needed often isn't the person who drew it. Once the drawing exists, the shop can only trust the drawing.

So when a part fails inspection, the visible problem is on the bench and the cause may sit several steps upstream. The defect shows up on the inspection bench, but it often starts in the drawing.

Even inspection is moving earlier. On October 21, Siemens and NVIDIA announced a project at the Siemens Electronics Factory in Erlangen, Germany, that prepares circuit-board inspection in a virtual 3D environment before the first physical board exists ([3D Printing Industry](https://3dprintingindustry.com/news/siemens-and-nvidia-want-to-train-inspection-before-the-first-build-could-3d-printing-benefit-255981/)). The reference for every check is a digital twin of the "golden board," built from the PCB design, the bill of materials and component data. They're aiming for up to 85 percent less manual effort to build inspection programs and 40 percent fewer false calls, and the article says plainly that those numbers are targets. I like the idea. Because the golden board comes from the design, a mistake in the design would become part of the reference, and inspection trained on it would pass boards that carry the same mistake.

Kato also explained why feedback from downstream rarely fixed anything. As a parts provider, CADDi couldn't change the design. It sent feedback to engineers, he said, and the engineers had no incentive to act on it. His answer is what he calls a data flywheel from downstream to upstream, so people early in design can see the defects that similar parts had while they're still working.

I spent ten years running a large furniture ODM factory, where we designed and built products that other companies sold under their own names. Reading Kato's number from that side, I take it as a claim about translation between the person with the need and the shop.

## Four front doors

Four credible moves in October brought AI closer to the order, and I think each one deserves credit. I scored them using only what each company has published or said on camera.

| Company | Input | Where failure feeds back |
|---|---|---|
| 3Descu (3D printing service, Romania) | A link to an STL or OBJ file, a material and a quantity | At the production team's file review; pricing may be adjusted if it finds technical issues |
| Cadence AuraStack AI Super Agent at Nokia | Nokia engineers' electronic system design work | Inside design: the agent helps "close multiphysics analysis loops" |
| Dassault Systèmes agents in NVIDIA's GTC Berlin demo | An existing Volkswagen Golf door design to adapt for the Tiguan | Simulation results "return to the design agent for refinement" |
| CADDi | A customer's requirement, passed to CADDi's AI through a hardware engineer | What Kato calls a data flywheel from downstream to upstream |

**3Descu.** Since mid-October, an engineer working in ChatGPT, Claude, Cursor or VS Code can get a production quote from 3Descu, a 3D printing service in Târgu Jiu, Romania, through the Model Context Protocol ([3D Printing Industry](https://3dprintingindustry.com/news/3descu-enables-3d-printing-quotes-through-chatgpt-and-claude-255887/); [MCP Registry entry](https://registry.modelcontextprotocol.io/v0/servers?search=3descu)). The input is a link to an STL or OBJ file, plus a material and a quantity. Quoting stops short of placing an order. The company's "production team reviews every file before manufacturing begins," and according to its quotation documentation, pricing may be adjusted if that review finds technical issues.

**Cadence and Nokia.** Cadence announced on October 21 that Nokia is deploying its AuraStack AI Super Agent, which automates "schematic capture, placement, routing and multi-objective optimization" ([Cadence press release](https://newsroom.cadence.com/press-releases/press-release-details/2026/Cadence-AI-Super-Agents-Enable-Nokia-to-Accelerate-Electronic-System-Design-on-Millennium-M2000-Supercomputer/default.aspx)). Cadence says the platform helps Nokia "accelerate targeted workflows by 5X" and compress design and analysis cycles "from months to days," while keeping sensitive data and IP inside Nokia's environment. What goes in is Nokia's own engineering design work.

**NVIDIA and Dassault Systèmes.** In NVIDIA's GTC Berlin video on super agents, "an engineer needs to adapt a Volkswagen Golf door design for the Tiguan" ([NVIDIA on YouTube](https://www.youtube.com/watch?v=IqhDPbRrsh4), quoted from the auto-captions). A Dassault design agent "selects a compatible Golf door design" and reshapes it. When a simulation agent finds "a vibration problem," "the results return to the design agent for refinement," and then "the engineer reviews the refined designs and selects the final one." The video is a demo, and its loop begins with a door that already exists.

**CADDi.** Kato describes the start of the workflow this way: a customer's requirement comes in through a hardware engineer, and CADDi's AI reads it and finds the closest designs the company has already made ([theCUBE on YouTube](https://www.youtube.com/watch?v=qhYhW5sSrrw), paraphrased from auto-captions). It finds the changes required and flags their risks. After detail design, it checks the drawings and 3D CAD models and flags manufacturing and quality risks before production. Kato said the agents report to the people who use them, and those people make the decisions.

## What the scorecard shows

All four are real progress. In each, the input is geometry or a requirement that has already passed through an engineer. CADDi gets closest to the person with the need, since the requirement its AI reads starts with a customer, but it still reaches the AI through an engineer, and the AI's first move is to find an existing drawing.

I agree with that first move. Kato's warning that in manufacturing, change is a risk, is the best objection to Generative Manufacturing (GenM) I've heard. My answer is that the request starts from the requester's words, and what gets generated is a verified path to meet it. That path can reuse a proven design and change only what the request needs, which puts his approach and my criterion closer together than they first look.

## The open question

I don't yet know what it would take for the requester's words to be the input. Formic, which sells robots as a service, gave me a plain phrase for part of it. In its October 22 funding release, Formic says it "takes responsibility for the outcome of its systems, not just the installation" ([Formic release via The National Law Review](https://natlawreview.com/press-releases/formic-raises-50-million-scale-physical-ai-across-american-manufacturing)). That sentence is about Formic's own robots, and I'm borrowing only the words. In Generative Manufacturing (GenM), that is part of what a fulfillable commitment means: someone answers for the outcome before the first part is made, and the result is checked against the request after.

The rest is about where defects go. If Kato's data holds, many defects could be caught at the request and at the drawing it became. A system that took the requester's words as input would have to send each inspection failure back to those words as well as to the drawing, so the next order starts better.

I hold that as a criterion, and I haven't shown it working end to end. What these four companies have built makes it easier to picture. Follow along if you want to see how this develops.

## Sources and caveats

- Yushiro Kato on theCUBE: https://www.youtube.com/watch?v=qhYhW5sSrrw . All Kato remarks are paraphrased from YouTube auto-captions, which spell the company Caddy, and no person has checked them. His figures are his spoken claims about CADDi's data, and I haven't verified them.
- 3D Printing Industry on 3Descu: https://3dprintingindustry.com/news/3descu-enables-3d-printing-quotes-through-chatgpt-and-claude-255887/ . MCP Registry entry: https://registry.modelcontextprotocol.io/v0/servers?search=3descu
- Cadence press release on Nokia: https://newsroom.cadence.com/press-releases/press-release-details/2026/Cadence-AI-Super-Agents-Enable-Nokia-to-Accelerate-Electronic-System-Design-on-Millennium-M2000-Supercomputer/default.aspx . The 5X figure is Cadence's and applies to "targeted workflows."
- NVIDIA, GTC Berlin super agents video: https://www.youtube.com/watch?v=IqhDPbRrsh4 . Quotes come from the video's captions, and the video is a demo.
- 3D Printing Industry on Siemens and NVIDIA virtual inspection: https://3dprintingindustry.com/news/siemens-and-nvidia-want-to-train-inspection-before-the-first-build-could-3d-printing-benefit-255981/ . The 85 percent and 40 percent figures are the project's targets.
- Formic funding release, as syndicated by The National Law Review: https://natlawreview.com/press-releases/formic-raises-50-million-scale-physical-ai-across-american-manufacturing

Reference page: [https://whatisgenm.com](https://whatisgenm.com)

Generative Manufacturing (GenM) is the manufacturing paradigm in which AI compiles human intent into fulfillable physical outcomes, so the demand side speaks in intent and verified engineering paths make good on it.
