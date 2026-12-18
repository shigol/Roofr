# Roofr prep pack: Senior Director, Product Growth

Interviews Dec 19 to 23, 2026. Written Dec 18 from the posting, Roofr's own site (475 pages in `kb/`), the notes in `notes/`, your two 2024 Miro boards and your CV facts. Anything marked "inferred" is my reading, not something a source says.

## The mission this pack is built around

From the posting, in Roofr's words: "You'll work at the intersection of product, data, and go-to-market: designing the activation and expansion paths that keep contractors engaged, surfacing product signals that unlock sales conversations, and building a stronger self-serve experience anchored in friction-less SMB UI/UX."

That sentence has four parts, and every answer you give should land on one of them:

1. Activation and expansion paths that keep contractors engaged.
2. Product signals that unlock sales conversations (the hybrid motion).
3. A self-serve experience with frictionless SMB UX (self-serve revenue, Measure+, in-product upgrades).
4. Leading the Growth team: Engineering, Design, Data Science and a Principal PM, with a fast experiment culture.

They measure the role on three things: software adoption across subscribers, how well the hybrid motion runs, and self-serve revenue (shared with the GM of Measurements). You report to the CPO and sit on the product leadership team. The posting also says the starting pieces exist: "a clear activation metric", a hybrid model "actively evolving", and AI Receptionist "ready to scale". An earlier version of this posting (Head of Product Growth, [Greenhouse 4694223005](https://job-boards.greenhouse.io/roofr/jobs/4694223005)) also gave the role the roadmap for Roofr Voice, the AI voice agent. Expect AI Receptionist to be yours.

## Your one-line pitch

You've done this exact job three times: grew self-serve on top of a sales-led business and moved it from transactional deals to subscriptions at Ansarada, ran activation and engagement for Miro's product-led motion as ARR went from $100M to $500M, and drove retention through multi-product adoption at Riverside while it went from $30M to $100M ARR. Now you build with AI agents every day.

Say it in your own words. The order matters: hybrid first, because that is the hardest part of their brief and the rarest in candidates.

## Roofr today, in numbers you can quote

- Customers: "over 12,000 roofing companies" in Jan 2025, "more than 15,000 contractors" in Nov 2025 ([Series B post](https://roofr.com/blog/roofr-raises-series-b-funding-from-tcv-and-abc-supply-to-expand-roofing-crm); [ABC post](https://roofr.com/blog/roofr-and-abc-supply-launch-integrated-measurement-reports-inside-myabcsupply)).
- Funding: YC 2017, seed $4.25M (2021), Series A $23.5M (Oct 2023), Series B led by TCV with ABC Supply (Jan 28, 2025, amount not disclosed). No ARR is public.
- Team: "10 people to 150+" (Jan 2025); Built In shows about 207 (Nov 2026, unverified). New execs: CRO Ryan O'Nell (May 2025), CFO Kathy Arcano (Jan 2026), COO Dave Zinman (Mar 2026).
- Plans since the 2026 repricing: Starter $0 plus $19 per report, Measure+ $109/mo, Essentials $249/mo, Scale $349/mo, annual about 15% off. Add-ons: Instant Estimator, SMS $49, Roofr Sites and AI Receptionist ($99/mo, first month free). Unlimited seats on paid plans, so expansion can't come from seats ([pricing](https://roofr.com/pricing); help center pricing update 2026).
- Their own framing of the change: "what started as a measurement tool is now a full platform" and "our pricing was still built like a one-off reports company" (help center, pricing and packaging update 2026).
- Strategy: 2025 was catching up on CRM features; 2026 is "platform depth" (Mackensey Young and Richy Nelson in the [2025 wrap-up](https://roofr.com/masterclass/2025-wrap-up) and Rooftop Roundup). Richy says AI is a "trust issue" for roofers and that Roofr runs on an enterprise Claude license internally.
- Market signals they talk about: homeowners pick quotes 10 to 15% cheaper, insurance work is shrinking so retail roofing is growing, PE roll-ups are buying roofers (CEO Q&A, [Roofing Contractor, Feb 2026](https://www.roofingcontractor.com/articles/101945-roofing-industry-q-and-a-2026-roofr)).
- Their research: 74% of homeowners rank responsiveness above price; 75% prefer a roofer who takes online payment (2026 Homeowner Report). Median customer revenue $5M, roofers save about 8 hours a week with tech (2025 industry report). Use these, they're Roofr's own numbers.

More detail: `notes/product.md`, `notes/masterclass.md`, `notes/market-and-customers.md`, `notes/company.md`, `notes/interview-process.md`.

## Where growth leaks today (your point of view)

These come from their help center, pricing and webinars. Each one maps to a part of the mission. Bring two or three, phrased as hypotheses to test, never as verdicts.

**Activation and expansion paths**
- The likely aha is "report to signed proposal in minutes", and it needs a catalog, a template and supplier pricing first. Today that setup is done by people: a setup form, about 5 business days of building, up to three 45-minute calls, 2 to 4 weeks in total ([implementation](https://roofr.com/implementation)). That is great service and slow time to value. Jumpstart (pre-filled catalog) is the start of a self-serve path.
- Hands-on onboarding starts only after someone subscribes. Starter users, the biggest group, get videos and the help center.
- Payments, texting and GoodLeap financing each need an approval step (underwriting, carrier registration, API keys) that takes days to two weeks. Time to first payment is a good adoption metric to instrument.
- Mackensey herself says customers tell them "I didn't know you had that". Feature discovery is an admitted gap.
- Dashboards (speed to lead, close rate, lost reasons) are Scale only, and they're only as good as the data entered. Richer data entry is an engagement metric in its own right.

**Product signals for sales**
- Every feature post ends with "book a call with your account manager", and in-app upgrades go to Settings, then a meeting. The handoff exists, but there is no visible signal model for when a human should step in (inferred).
- Signals worth testing: hitting the 10 free proposals on Starter, report volume that makes Measure+ cheaper, a first Instant Estimator lead, adding a second team member, connecting a supplier, first payment taken, AI Receptionist trial minutes.

**Self-serve and SMB UX**
- Reports are the wedge and a transactional revenue line: $19 on Starter, $13 on paid plans. Measure+ at $109 is the self-serve upgrade for frequent report buyers. That is a usage-to-subscription problem, and they share it with the GM of Measurements (Doug Baerlein, per the [About page](https://roofr.com/about)).
- Starter reports are "estimated" at 24 hours, so first value isn't instant. DIY reports are instant but take effort.
- Their own 2024 words to you: "We must simplify", the "swiss army knife" problem. The 2026 depth push adds more surface, so this risk is bigger now.

**AI Receptionist**
- On any plan, first month free, then $99 for 200 minutes. Pilot of about 20 to 30 contractors who were already paying $200 to $400 for point tools ([AI Receptionist demo](https://roofr.com/masterclass/ai-receptionist-demo)).
- Activation risk: setup needs call forwarding set at the phone carrier, outside Roofr, and quoting on a call needs a fully set Instant Estimator. The second one is also a cross-sell.

## Your stories, mapped to the mission

Use STAR, short, one story per question. Facts below are from your CV fact bank; the private ones are for interviews only.

**1. Hybrid motion: product signals that unlock sales (lead with this)**
- Ansarada: built product-led growth on top of sales-led, grew self-serve to 20% of ARR, and moved the business from transactional deals to SaaS subscriptions. Roofr has exactly that mix: transactional reports plus subscriptions. Say so.
- Ansarada, Bidder Engagement Score: you pulled the voice-assistant project after interviews showed it solved no real problem and backed the score instead, which predicted whether a bidder would go forward. The same idea fits here as a "ready to talk to sales" score built from product behavior. Your 2024 board already made this link.
- Ansarada, Pathways Marketplace: when the CMO broke a budget agreement you pulled traffic from non-homepage pages and converted about 3 to 4% to SQL. Shows you think in pipeline, not just usage.

**2. Activation and expansion paths**
- Miro: owned onboarding, activation, engagement and retention for the product-led motion, accountable for two company metrics (activated and engaged users). When activation slid after the COVID peak, you rebuilt onboarding as a personalized flow by role, use case, creating vs joining, live vs async and prior knowledge, with four persona teams, and reversed the decline. Lenny's Podcast later named Miro's onboarding one of the best.
- Riverside: drove +1% month-over-month account retention through creator suite adoption. That is the "multi-product retention" line in their brief.
- Ansarada, milestones: users needed only 2 to 3 milestones, so you reused the priority flag and due dates instead of building a feature, and got 50% adoption. A good "simplify instead of add" story for the swiss army knife risk.

**3. Self-serve revenue and SMB UX**
- Miro: ran upsell and free-to-paid experiments on the free product. Be precise: you led retention and partnered with the Growth PM who owned monetization. Don't claim you owned pricing at Miro.
- Miro, TalkTrack: research showed solo and async creation come before live collaboration; share-loop experiments added about 20K engaged users a month, and the work led to TalkTrack, now a paid-tier differentiator. Use it if asked about influencing another team's roadmap, not as the headline.
- Riverside: built podcast and video hosting from scratch (the 0 to 1 creator suite) for a product-led business of small creators. Small creators behave a lot like small roofing shops: busy, not technical, and they judge the product in the first session.
- Markets.com: cut CAC 70% with automated lead generation and onboarding. Older, but it is the self-serve plus sales story in fintech.

**4. Leading the team and the experiment culture**
- Miro: led the Product Growth Retention group, four teams each with a PM, design and engineering. Gave the team permission to fail (70% failed experiments was fine), used a fast 7-day aha metric. Built the quantitative model that won analyst headcount and became the standard for headcount asks.
- People: promoted Vicki to Senior PM; built a team strong enough to run without you. The Principal PM will report to you, so have one development story ready.
- Failure story: the Notifications team (no clear identity in the first 60 days, you caught it late) or the Learning Center (adoption 2% to 4% against a 10% bet). Pick one, own it, give the lesson.

**5. AI product (their "meaningful differentiator")**
- Riverside: drove AI agents and MCP with other PMs, built the MCP for Publishing and a marketing agent for creators. Richy said roofers already use Roofr through Claude and that Roofr is launching what the transcript spells "NCP", most likely an MCP (inferred). You built exactly that at Riverside.
- Your own product: a multi-agent job search system on Claude Code, Codex and MCP, with an evals harness (gold sets, holdouts, a second model checking the first). Keep it to one or two lines; it proves hands-on, it isn't the job.

**6. Data fluency**
- You self-serve analysis in Amplitude and FullStory and connect Amplitude to Claude to build dashboards. Their stack names Amplitude, HubSpot and Snowflake. You have not claimed HubSpot or Snowflake before, so don't now. Say you work with the data scientist on warehouse work and do your own product analysis.

## The likely loop (inferred)

No Roofr PM interview report exists online (Glassdoor, Blind and Dataford checked Dec 18; Reddit search failed). Other Roofr roles show: recruiter screen, hiring manager, a practical exercise (a "pilot project" or presentation), a team panel, then a final "leadership alignment" talk, about 23 days end to end. Here it's four interviews in five days, so expect the exercise to be small or skipped.

Likely people, in rough order:
- **Rajiv Jhurani, CPO (your manager).** Was SVP Product in 2023. His public views: roofers should judge tools by "revenue, speed to lead, and close rate", and homeowners will expect a digital, "world-class" experience ([2023 interview](https://www.roofingcontractor.com/articles/98495-talking-technology-with-roofr)). Bring metrics and a crisp operating plan.
- **Richy Nelson, founder and CEO.** Third-generation roofer. What he told you in 2024 (your board): "Roofing is our superpower", no expansion beyond roofers, feedback drives the roadmap, simplicity matters. You have a relationship from 2024. Lead with mission and roofers, not frameworks.
- **A go-to-market leader**, likely CRO Ryan O'Nell (ex GitLab, New Relic, SurveyMonkey, Salesforce) or someone from sales. He'll test the hybrid motion: how product signals become pipeline, who owns the lead, how you avoid fighting sales.
- **A peer or the team**: Doug Baerlein (GM Measurements, shares the self-serve revenue goal), Rachel Gould (engineering manager for growth and the AI platform team), Rob Simon (senior director of product design), or Raafi Mohammed (principal PM, product growth, who led the AI Receptionist pilot and would report to you).

## Questions to ask

Pick two or three per interview. Don't ask what the site already answers.

For Rajiv:
- What is the activation metric today, what's the current rate, and where does it break?
- Software adoption is one of my three metrics. How do you split adoption ownership between Growth and the core product squads?
- What does a great first 90 days look like to you, and what would make you worried by month three?
- Why is the role open now?

For Richy:
- What did the 2026 repricing teach you about which customers value what?
- Where do you see AI Receptionist in two years: an add-on, or the front door to Roofr?
- What would you want a roofer to say about Roofr's self-serve experience a year from now?

For the go-to-market leader:
- Which signals already send an account to sales today, and which ones does sales trust?
- How is a self-serve upgrade credited when a rep also touched the account?
- Where does the hybrid motion create friction for your team today?

For Doug, Rachel, Rob or Raafi:
- How do report-only customers move to Measure+ or a CRM plan today, and what stops them?
- What does the data stack look like in practice: is product data in Amplitude joined with HubSpot and billing in Snowflake?
- What did the AI Receptionist pilot show about who activates and who drops?
- What would you most want from a new growth leader?

## What changed since your 2024 boards, and what to drop

Your Nov 2024 board ("My thoughts on Roofr so far") had good bones. Keep:
- Value creation (core product) vs value realization (growth). It's still the cleanest way to explain the role.
- "We must simplify", starting with onboarding and activation.
- "Layer PLG with human touch". That is now literally their hybrid motion.
- The bid score idea from Ansarada as the template for product-qualified signals.
- Your questions on migrating customers from other CRMs and contextual in-product education. Both are still open.

Update:
- "Why are there no annual plans?" They launched annual billing in 2026. Ask what it did to churn instead.
- Seasonal churn: still the right worry. Ask how annual plans and the payments product changed it.
- AI was "Level 3, someday". It's live now (AI Receptionist, Sites, an MCP). Put it in the middle of your plan.
- The ARR goal of $100M by end of 2027 with 35K customers at $3K ACV: don't repeat 2024 numbers as current. The 2026 prices put Essentials at about $3K a year, so the ACV assumption still roughly holds, but the customer count is about 15K (Nov 2025).
- NSM "completed jobs": they now say they have "a clear activation metric". Ask what it is before offering yours.

Drop:
- Geo expansion (Australia, South Korea, Germany). Richy keeps "blinders on roofers", and the posting has nothing on new countries. It reads off-mission.
- The TAM math ($250M to $750M on one board, "$1B TAM" on another). Inconsistent, and nobody asked.
- "The expectation of growth teams owning core feature adoption is not healthy long term." The role is measured on software adoption, so this line now argues against the job. Reframe it: Growth owns adoption, and partners with the squads to fix the product when adoption is blocked by the product itself.
- The heavy framework vocabulary (TARS, RO40, WSLL) in front of the CEO. You didn't get the offer with that board, so talk in roofer outcomes: faster quotes, more closed jobs, getting paid sooner.

## Risks and how to handle them

- **Location.** The posting says "Based in the US or Canada" and the pay is location based. You say the founder is open to remote for you. Confirm it with Toni in writing before the first interview, and have your working-hours answer ready (below).
- **Time zone.** Tbilisi is 9 hours ahead of New York and 12 ahead of California. 5 PM to 1 AM Tbilisi covers 8 AM to 4 PM Eastern. Say how many overlap hours you'll keep every day and how you've run teams across time zones before (Sydney and Ho Chi Minh City at Ansarada).
- **Level.** This is a Senior Director seat; your titles were Group PM and Product Lead. Talk scope, not titles: four teams at Miro, two company metrics, reporting to the CEO at Riverside.
- **Tools.** HubSpot and Snowflake are named and not in your record. Don't stretch.
- **Speed.** Four interviews in five days, then the company shuts down for the holiday week. Plan prep the day before each one.
- **Culture signals.** Glassdoor is strong (4.6 from 74 reviews, 94% CEO approval) but recurring cons are top-down decisions, an outdated tech stack and limited upward mobility ([Glassdoor](https://www.glassdoor.com.hk/Reviews/Roofr-Reviews-E2379934.htm)). Worth a gentle question about how decisions get made.
- **Leaving Riverside.** Use your interview line: you had to move to a country where Riverside doesn't support remote work, and you have a reference from the CEO.

## Reply to Toni (draft, send from your own Gmail)

Subject: Re: Availability

Hi Toni,

Thanks for moving fast on this. Here's when I'm free, all times Eastern:

- Fri Dec 19: 8 AM to 4 PM
- Mon Dec 22: 8 AM to 4 PM
- Tue Dec 23: 8 AM to 4 PM

I'm on GMT+4, so these are my afternoon and evening hours. Happy to stack two interviews on the same day if that helps the schedule.

Looking forward to it,
Eugene

(Adjust the hours if you have other plans those days. Your connected calendar showed nothing on Dec 19 to 23, but it's the eugene.segal.pm calendar, not your main one.)
