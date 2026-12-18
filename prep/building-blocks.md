# The three building blocks: activation metric, hybrid motion, AI

The posting says: "Initial building blocks are already in place. We have a clear activation metric that guides both our self-serve and sales-assist motion, a hybrid model that is actively evolving, and an AI product line in AI Receptionist that is ready to scale. The job is to take what's working, sharpen it, and build on top of it."

And you're measured on three things: software adoption across the subscriber base, orchestration of the hybrid motion, and self-serve revenue growth (shared with the GM of Measurements).

So the three blocks line up with the three metrics: the activation metric drives adoption, the hybrid model is the motion you orchestrate, and AI Receptionist is the newest self-serve revenue line. Below is what each block most likely is, what the evidence says, and what you'd propose. Roofr never publishes the activation metric itself, so that part is a reasoned guess you confirm in the interview.

## 1. The activation metric

### What the sources say

- A 2025 Roofr posting for Senior Growth PM (Growth pod, reporting to a VP of Product Growth) listed the KPIs as "activation rate, time-to-value, and self-serve revenue", and had the PM own the "Activation and Adoption roadmap" and decide which events to track ([Built In LA](https://www.builtinla.com/job/senior-growth-product-manager-growth/6999572), removed Sep 25, 2025). So activation has been a named KPI for at least a year.
- Roofr's G2 page sells one moment above all: order a measurement, then "instantly convert" it into a ready-to-sign proposal ([roofr.com/g2](https://roofr.com/g2)).
- The Quick Launch guide is four steps: catalog, proposal template, proposal, invoice ([help center](https://help.roofr.com/en/articles/15525356-featured-roofr-quick-launch-guide)).
- Onboarding "begins once your subscription is activated" and its goal is "to get your account set up properly" (catalog, templates, Instant Estimator prices, supplier links) in 2 to 4 weeks ([implementation](https://roofr.com/implementation)).
- Starter gives 10 free proposals, then you need Essentials ([FAQ](https://roofr.com/faqs)).
- Case studies all measure the same before and after: time to build an estimate (30 to 45 minutes down to about 5) and close rate ([notes/market-and-customers.md](../notes/market-and-customers.md)).
- What Roofr told you in 2024 (your board, your own label "assumption"): "AHA: sending proposal (the real value). Leading to aha: do measurement." NSM: completed projects per month.

### My best guess

The activation event is **a first proposal sent to a homeowner, built from a Roofr measurement, within a set number of days of signup** (most likely 7 or 14). Three reasons:

1. It's the moment every customer story is about: a professional proposal in minutes instead of an evening.
2. It works for both motions, which the posting stresses. A Starter user can hit it alone with the 10 free proposals. A sales-assisted subscriber hits it at the end of implementation. One metric, two paths.
3. It needs the hard setup to be done first (catalog and a template), so it predicts retention far better than "ordered a report", which a one-off buyer can do and never return.

Close alternatives they might use instead: "first proposal signed" (stronger, but depends on the homeowner, so it's noisy and slow), or "proposal sent plus a job moved on the board" (adds CRM depth).

### What you'd do with it

- Ask what it is in the first interview, then build on their answer. Don't present a different metric as if theirs is wrong.
- Split it into steps you can see and fix: signup, first report, catalog ready, first template, first proposal sent, first proposal signed, first invoice or payment. Find the biggest drop.
- Measure time to activation separately for self-serve signups and sales-assisted accounts. The 2 to 4 week implementation is the number to beat for the second group.
- Add a second-level "adoption" metric for the subscriber base, since that's what you're measured on: how many of the core modules an account uses each month (proposals, job board, invoicing or payments, material ordering, automations). Riverside's +1% month-over-month retention came from exactly this, adoption of more of the suite.

## 2. The hybrid model

### What it is today

Roofr sells three ways at once. The posting calls it "a hybrid model that is actively evolving", and the evidence shows why: new pricing in 2026, a new CRO in 2025, and an SDR team being rebuilt now.

**Self-serve (no human needed)**
- Starter: free plan, $19 per report, a basic job board and 10 free proposals.
- Measure+ at $109/mo: cheaper ($13) and faster reports, bought online.
- Add-ons on any plan at any time: SMS ($49), Roofr Sites, AI Receptionist (first month free, then $99).
- Monthly plans, no contract, annual about 15% off. Mobile web app on every plan.

**Sales-assist (a human helps a self-serve user decide or set up)**
- "Talk to an expert" is the call to action on pricing, onboarding, feature gaps and annual discounts across the FAQ.
- Nearly every product post ends with "book a call with your account manager" to upgrade. Upgrading inside the app goes to Settings, then "book a meeting with your account manager".
- Inbound SDRs qualify leads and hand them to account executives, using HubSpot, Aircall and Intercom, in English and Spanish ([open SDR role](https://job-boards.greenhouse.io/roofr/jobs/4762570005), Dec 2026).
- Free implementation: setup form, the team builds your catalog and templates, up to three calls, then a customer success manager.

**Partner-led (suppliers sell for Roofr)**
- Territory reps enable ABC Supply, SRS and QXO branch staff to sell Roofr, and travel to branches 1 to 2 weeks a month ([open territory role](https://job-boards.greenhouse.io/roofr/jobs/4764229005), Dec 2026). Reports can also be ordered from inside myABCsupply.

The gap I see (inferred): the human paths are triggered by the customer asking ("talk to an expert", "book a call"), not by product signals. That's the part of the brief that says "surfacing product signals that unlock sales conversations".

### What should be self-serve and what shouldn't (your proposal)

| Who | Motion | Why |
|---|---|---|
| Solo roofers and crews of 1 to 3, new businesses | Self-serve end to end, Starter to Measure+ or Essentials | Price-sensitive, buy on their phone at night, the biggest group. A rep costs more than they pay. Make setup self-serve: import past quotes, Jumpstart catalog, a starter template. |
| Report-only buyers | Self-serve, with an in-product nudge to Measure+ | Pure usage math: past about 15 reports a month, Measure+ is cheaper. Show them the saving at checkout. Shared goal with the GM of Measurements. |
| AI Receptionist, Sites, SMS | Self-serve trial and purchase | Already built that way. Growth's job is trial-to-paid and setup completion. |
| Teams of 4+ or Essentials accounts showing Scale behavior | Sales-assist, triggered by signals | They need crews, job costing, dashboards and permissions. Worth a call when the signals fire. |
| Switchers from AccuLynx, JobNimbus, Jobber | Sales-assist with a migration offer | Six of 17 case studies are switchers. Their blocker is data lock-in (photos, files), which a human plus an import tool solves. |
| $5M+ contractors, multi-location, PE roll-ups | Sales-led | Richy says Roofr is "moving upmarket" and many PE roll-ups already use it. Needs a proper sales cycle and implementation. |
| Supplier-referred accounts | Partner-led, then the same signals | Track them separately; they may activate faster because the supplier link is there from day one. |

### Signals that should start a sales conversation (product-qualified accounts)

Score accounts on behavior, the way you did with the Bidder Engagement Score at Ansarada:
- Hits the 10 free proposal limit on Starter, or sends 3+ proposals in the first week.
- Adds a second and third user, or connects a supplier account.
- Report volume that makes Measure+ or Essentials cheaper than pay-as-you-go.
- First Instant Estimator lead, or first AI Receptionist booked appointment.
- Takes a first online payment, or starts the Payments application and stalls.
- Views the Scale-only dashboards page or crew features repeatedly.
- Negative signals too: catalog never set up by day 7, no proposal by day 14. Those go to an implementation or success touch, not to sales.

Then agree with the CRO how a signal becomes a lead, who owns it, and how a self-serve upgrade that a rep also touched gets credited. That agreement is most of "orchestration of the hybrid motion".

## 3. The AI investments

### What exists today

**AI Receptionist ("Roofr Voice" internally)**
- What it does: answers missed or after-hours calls, asks qualifying questions, checks the address is a real house, pulls the roof footprint, quotes a price through the contractor's own Instant Estimator, books an appointment and writes everything into the CRM. A model judges how the homeowner reacted to the estimate to help qualify the lead. It recognizes existing customers by phone number and sends them to a human. It also filters spam calls, which the team didn't plan for and customers love (Rachel Gould, [Using AI as a roofer](https://roofr.com/masterclass/using-ai-as-a-roofer); Raafi Mohammed, [AI Receptionist demo](https://roofr.com/masterclass/ai-receptionist-demo)).
- Commercials: works on any plan, first 30 days free, then $99/mo for 200 minutes, no overage charged in 2026, about 15% off annual. Pilot of about 20 to 30 contractors; over 90% stayed under 200 minutes. Pilot customers were already paying $200 to $400 a month for AI answering tools that didn't connect to their CRM.
- Status: launched at Roofr Builds on Oct 22, 2026 ([press release](https://roofr.com/blog/roofr-announces-new-ai-receptionist-and-more-at-roofr-builds-fall-2026)), still beta through 2026. English only, inbound only, "first available" booking only.
- Stated roadmap: fully custom conversation flows, handling existing customers (reschedule, cancel, warranty questions), and outbound calls (Raafi in the demo).
- Dependencies: the carrier call-forwarding step happens outside Roofr, and quoting needs a fully set Instant Estimator. Most beta users cloned their best estimator for it.

**Roofr Sites (beta)**: AI-built roofing websites, imported from an existing site or Google profile, with an "autopilot" that suggests edits and monthly lead reports. Add-on, needs a custom domain ([help center](https://help.roofr.com/en/articles/16902065-how-to-manage-roofr-sites)).

**AI platform team**: Rachel Gould manages both the growth engineering team and "our new AI platform team" and has worked on AI at Roofr for about two years. Growth and AI share an engineering leader, so the person in this seat will work with her daily.

**An MCP or AI connector (coming)**: Richy says roofers already use Roofr "via Claude and via the browser connectors" and that "we're launching the NCP", most likely an MCP (inferred) ([Rooftop Roundup](https://roofr.com/masterclass/rooftop-roundup)). Earlier, Rachel said there was no API connector yet because of customer-data security. So this is a new surface being built now, and you built the MCP for Publishing at Riverside.

**Smaller AI uses**: AI translation for Spanish work orders; Instant Estimator pricing that uses "government data, artificial intelligence and machine learning" for automatic prices (Pete, in a masterclass). Mackensey's 2025 plan named AI websites, AI data reporting and AI agents for lead capture and voice, and promised no "AI slop".

**Inside the company**: everyone has an enterprise Claude license and agents run parts of the development process (Richy and Rachel). A Senior AI Quality Engineer was hired in mid-2026 and interviewed on "system design for AI evaluation" (Glassdoor review), so they're investing in evals.

### What "ready to scale" means for growth

The product works and has a price. Scaling it is a funnel problem, which is your job:

1. Awareness and trial start: who sees the offer, where (missed-call moment, Instant Estimator setup, onboarding).
2. Setup complete: number live and call forwarding done at the carrier. This is the step most likely to leak because it's outside Roofr. A guided, carrier-specific walkthrough or a "test call" check would help.
3. First real value: first answered call that ends in a booked appointment. That's the AI Receptionist's own activation metric.
4. Trial to paid at day 30.
5. Retention and expansion: minutes used, appointments booked, jobs won from those appointments.

Ideas to bring, framed as tests:
- Show the value in the roofer's language: "AI Receptionist booked 6 inspections worth about $X this month" in the app and by text. Richy says roofers distrust AI, and booked jobs build trust.
- Use it as a front door, not only an add-on: a self-serve roofer who never set up Instant Estimator gets pulled into it by the receptionist setup. That's an activation lever for the whole platform.
- Price around value once there's data: the pilot showed people paid $200 to $400 for weaker tools.
- Next bets from their own roadmap, ranked by growth impact: existing-customer calls (retention), outbound follow-ups on unsigned proposals (directly raises close rate), then custom flows.
- Instrument it with evals as it scales: wrong quotes and bad bookings cost trust fast. Ask how the AI quality work and growth experiments fit together.

## How this maps to you, in one breath

Hybrid: Ansarada, self-serve on top of sales-led, 20% of ARR, transactional to subscription. Activation: Miro, owned activated and engaged users and rebuilt onboarding. Adoption across modules: Riverside, +1% monthly account retention from suite adoption. AI: Riverside agents and the Publishing MCP, plus your own multi-agent product with evals.

## Questions that confirm or correct this page

- What is the activation metric exactly, and what's the time window?
- Which signals send an account to sales today, and who owns that lead?
- What share of new revenue is self-serve vs sales-assisted vs partner?
- For AI Receptionist: trial starts, setup completion, trial-to-paid so far? Who owns the AI Receptionist roadmap after launch, this role or the AI platform team?
- Is the MCP launch part of Growth's scope?
