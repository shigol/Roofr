# Roofr product notes for the Senior Director, Product Growth interview

Built from the crawled kb (fetched 2026-12-18) plus the pricing summary (roofr.com/pricing, 2026-12-17). Source URLs are in parentheses. Short forms: PB = roofr.com/product-blog/, HC = help.roofr.com/en/articles/. Plan gating is thin in the help center. Many blog posts still use the old plan names (Pro, Premium, Elite) and say so. I mark where a plan assignment is my reading.

## 1. Product map today

Roofr started as a measurement tool and is now a roofing CRM. Its own words: "what started as a measurement tool is now a full platform" and "our pricing was still built like a one-off reports company" (HC 15545259-roofr-pricing-and-packaging-update-2026). The 2024 recap says Roofr "went from your favorite measurement tool" to end-to-end software, with 33 releases that year (PB roofr-recap-2024-year-in-review).

Plans (pricing summary): Starter $0 plus $19 per report. Measure+ $109/mo. Essentials $249/mo ($209 yearly). Scale $349/mo ($299 yearly). Annual is about 15% off, month-to-month stays (HC 15545259). Paid plans get unlimited seats, "unlike other CRMs" (roofr.com/faqs). Core plans were migrated March to May 2026 with 30 days' notice, and legacy plans are retired (HC 15545259).

**Measurements**
- Roofr Reports are aerial reports with area, facets, pitch, ridges, valleys and a diagram. They can be ordered "in less than 60 seconds". Extras at checkout: material calculations, waste recommendation, faster guaranteed turnaround, ESX file (HC 15555058-how-to-order-a-roofr-measurement-report).
- Pricing: $19 on Starter, 24h estimated, with paid rush of 2, 6 or 12 hours. $13 on paid plans, as fast as 2 hours (roofr.com/faqs).
- DIY reports (draw the roof yourself, or from a blueprint): Starter buys credits at $3.50-$4. On Essentials or Scale they are free with own or Bing imagery, and premium imagery costs $2-$3.50 (roofr.com/faqs).
- Measurements page: unified reports by job address, versions, multi-building grouping, ZIP download (PB the-new-roofr-measurement-reports-page-ready-to-level-up-your-measurements).
- Claimed differentiator: Roofr is "the only service that allows you to edit a finished report" (roofr.com/faqs).
- Plan: Starter and up. Measure+ is the report-only upgrade with 2h or 6h delivery (HC 15545259).

**Xactimate ESX (Verisk)**
- ESX file add-on on any report order. The add-on is $10 with a subscription and "under $31" with a report (PB order-esx-reports-directly-in-roofr). Verisk collaboration announced April 15, 2026 (roofr.com/blog/roofr-verisk-team-up).
- The help center says ESX turnaround is best effort within 24h "during the BETA period" and not available for every roof shape (HC 15525823-how-to-manage-xactimate-ready-esx-files).

**Instant Estimator**
- A homeowner-facing instant quote by address, on a website, QR code, door hanger or ad. Leads feed the CRM (HC 16100150-roofr-a-z-platform-terms-explained).
- Built from your own per-material prices for low, moderate and steep slopes. It has questions, multi-story surcharge, financing options, a scheduling link, Google Reviews and a CompanyCam showcase (HC 16918818-how-to-manage-your-instant-estimator; PB new-in-roofr-google-reviews-on-instant-estimator).
- Paid add-on to any plan, even Starter. There is no free trial (roofr.com/faqs). Pricing summary: about $125-149/mo.

**CRM and job board**
- Kanban job board with customizable workflows and stages. Three stage categories are customizable. Completed, Lost and Unqualified are locked (HC 15533109-how-to-use-the-roofr-job-board).
- Job cards, tasks, stage-blocking tasks, tags, custom job names, multiple assignees and contacts, insurance fields, file manager, calendar (incl. repeating events), inbox, email templates.
- Multiple custom workflows are a Scale feature (HC 16100150).
- Starter includes a "job tracking board" and "limited CRM functionality" (roofr.com/faqs).

**Proposals**
- Built from a report plus catalog items. Options, upgrades, discounts with profit guardrails, financing, dynamic fields, templates (HC 15525824-how-to-create-a-roofr-proposal; PB introducing-discounts).
- Starter gets 10 free proposals. Essentials and Scale are unlimited (roofr.com/faqs).
- E-sign sits in Essentials per the pricing summary. PDF Signer for any PDF was Elite-only when launched (PB pdf-signer-turn-paperwork-into-progress).
- Profitability visibility can now be hidden by role (PB product-blogs, "Hide profitability").

**Invoicing and payments**
- Invoices from proposals, sent by email or text. Roofr Payments runs on Payabli. Cards cost 2.8% + 30c (Amex 3.25% + 30c). ACH is 0.5% capped at $40 (roofr.com/faqs).
- Platform fees can be passed to the homeowner and are billed daily (HC 15647278-how-to-manage-roofr-payments-platform-fees).
- No added subscription fee on Essentials or Scale (roofr.com/faqs).
- Payment automations send reminders and move jobs when invoices go past due (PB august-might-be-peak-vacation-season...).
- QuickBooks Online sync is a Scale item per the pricing summary. It is one-way, QBO only, one company, and manual export (HC 15601898-how-to-connect-roofr-with-quickbooks-online).

**Financing**
- GoodLeap on proposals and in Instant Estimator: "as low as" monthly payments and loan details tagged on the job (HC 15590005-how-to-offer-goodleap-financing-on-your-roofr-proposals).

**Material ordering and supplier integrations**
- Convert won proposals to material orders. Live supplier pricing and order status come from ABC Supply, SRS Distribution and QXO. Beacon was in beta in 2025 (PB roofr-q1-product-wrap-up..., PB roofrs-february-product-updates...).
- QXO now owns Beacon (my outside knowledge, not in the kb). The help center lists only ABC, QXO and SRS (HC 16100150).
- Jumpstart pre-fills a catalog with common items and supplier prices (HC 15633652-how-to-use-roofr-jumpstart). Limit: 20 branches per supplier (HC 15590921-integrating-qxo-an-end-to-end-guide).
- Roofr can place orders from inside myABC (PB new-features-to-be-thankful-for-this-november).

**Work orders and crews**
- Work orders are built from proposals or material orders, with photos, a measurement report and templates. They go to a crew by email or text and can auto-create a calendar event (HC 15634536-how-to-manage-roofr-work-orders).
- Crews hold trade, crew lead, licences and insurance with expiry alerts, plus optional crew approval (HC 15554059; HC 15554163).
- Spanish work orders use AI translation (PB new-in-roofr-spanish-work-orders).
- Crews and job costing sit in Scale per the pricing summary. In 2025 they were Premium and Elite (PB new-year-new-features...).

**Automations**
- Where / when / then rules: triggers, stage changes, tags, emails, texts, tasks. One AND or OR type per automation (HC 15620961-how-to-manage-roofr-automations).
- Automations for sales follow-up are an Essentials feature, and production automations a Scale one (HC 15545259).

**Job costing and dashboards**
- Job costing compares projected costs (proposal) with actuals (invoices and material orders) (HC 15647901-how-to-set-up-roofr-job-costing).
- Four performance dashboards (Job, Lead, Team, Lost jobs) are "for Scale users" (HC 16100150).

**SMS texting** is a separate paid add-on ($49/mo since Aug 1, 2025: 1,000 out and 1,000 in, a dedicated local number) (PB sms-moves-out-of-beta-in-roofr). Carrier registration is required (HC 15635297).

**AI Receptionist** and **Roofr Sites**: see section 5.

**Mobile/PWA:** a mobile-optimized website, deliberately not an app. Full platform, add to home screen on iPhone or Android (PB the-new-roofr-mobile-experience-app-like-without-the-app-store; HC 15545429-how-to-navigate-roofr-mobile). Included on every plan.

**Integrations**
- CompanyCam (photos in proposals and job attachments, historical sync of 100 projects at a time).
- Zapier (one-way, Roofr to other tools, with JobNimbus named as an example) (HC 15604925-roofr-x-zapier-connection-guide).
- Gmail, Outlook, Google Calendar.
- QuickBooks Online.
- ABC, SRS, QXO, Beacon.
- Verisk Xactimate (ESX).
- GoodLeap.

## 2. Launch timeline, newest first

Most posts carry no explicit date. Dates below come from titles, "coming soon" sequences and explicit statements. Treat month-level dates as inferred.

- **Dec 2026 (Nov 30-Dec 11):** hide profitability by role; faster Job Board (new tabs, independent column scroll, card customization); resend change orders; new dynamic fields; standardized units of measure (PB whats-new-in-roofr-nov-30-dec-11-2026).
- **Nov 16-27, 2026:** task due times; QuickBooks access by role (PB product-roundup-nov-16-27-2026).
- **Nov 2-6, 2026:** Outlook integration; CompanyCam historical sync; "send proposal to myself"; work order install date ranges (PB product-roundup-nov-2-6-2026).
- **Oct 26-30, 2026:** change-order automations (email or text); change supplier on a material order; send invoices by text (needs SMS add-on) (PB product-roundup-october-26-30-2026).
- **Oct 22, 2026 (Roofr Builds Fall 2026):** AI Receptionist, unlimited custom user roles, updates to Sites, Instant Estimator and Proposals, Spanish translation, bulk actions, payment schedules (roofr.com/blog/roofr-announces-new-ai-receptionist-and-more-at-roofr-builds-fall-2026).
- **Sep 9, 2026 (target):** AI Receptionist launch as an add-on, first month free then $99 (roofr.com/masterclass/ai-receptionist-demo).
- **2026 (undated):** rebuilt permissions with six roles; custom job names; repeating calendar events; Spanish work orders; Google Reviews on Instant Estimator.
- **Apr 15, 2026:** Verisk and Xactimate ESX collaboration (roofr.com/blog/roofr-verisk-team-up).
- **Mar-May 2026:** new plans (Starter, Measure+, Essentials, Scale) and annual billing roll out (HC 15545259).
- **Feb 2026:** refreshed mobile experience; Roofr Jumpstart; automation search and filter; Crews; previews of new dashboards (PB february-may-be-shorter-but-our-release-list-isnt).
- **Jan 2026:** Roofr Sites beta (AI-refreshed content); Work Orders 2.0; Google Reviews in Instant Estimator; automatic logo on reports; supplier order status updates from ABC, QXO and SRS (PB this-january-features-so-good...).
- **Nov 2025:** ABC order-complete emails; order reports from the myABC portal; job tags (PB new-features-to-be-thankful-for-this-november).
- **Oct 2025:** ESX beta; job reporting dashboard; PDF Signer; custom calendar event types; Google Calendar sync; first Roofr Builds event (PB treats-only-new-october-roofr-features...).
- **Sep 2025:** job close-date edits; dynamic fields; multiple assignees (PB this-september-fresh-features...).
- **Aug 2025:** work-order calendar events; PO numbers; delete proposals; payment automations (PB august-might-be-peak...).
- **Aug 1, 2025:** SMS leaves beta, $49/mo.
- **Jul 2025:** stage-blocking tasks; bulk catalog connect; better contacts (PB these-july-product-updates...).
- **Q2 2025:** platform fees; daily supplier pricing; Signatures beta; homeowner communications (PB roofr-q2-recap...).
- **Jun, May, Apr 2025:** adjustable quantities and reports in proposals; File Manager bulk actions and proposal search; proposal table view and unified Measurements page.
- **Mar 2025:** default job folders; preferred payment method; SRS beta (PB march-product-updates...). ABC Supply "officially live" post, with a Mar 21 webinar (year not stated, likely 2025) (PB abc-supply-roofr-introducing-real-time-pricing...).
- **Feb 2025:** job costing; Beacon beta; insurance fields; custom invoice numbers. New pricing took effect Feb 1, 2025: Pro $99, Premium $169, Elite "get in touch" (PB updates-to-roofrs-pricing...).
- **Jan 2025:** Work Orders beta; new Instant Estimator questions; ABC material ordering (PB new-year-new-features...).
- **2024 (recap):** Payments, Calendar, Discounts, multiple workflows, QR codes in Instant Estimator, first ABC integration.

## 3. The new-user journey

**Signup and first report**
- The kb has no signup walkthrough, so the first-run flow is a gap I could not see. What is visible: the free Starter plan, then Jobs, New, Report. Enter an address, pin the roof, pick secondary structures, add extras, order (HC 15555058).
- Starter delivery is "estimated" within 24 hours, so the first report is not instant. DIY reports are an immediate alternative.
- Proposal prompt on first use: choose Line Item Pricing (goes to Jumpstart) or Per Square Pricing (a single "Roof Replacement" template) (HC 15525824).

**Quick Launch Guide.** Four videos on catalog, proposal template, proposal and invoice. The page promises "build it fast and capture signatures online" (HC 15525356-featured-roofr-quick-launch-guide).

**Implementation program** (roofr.com/implementation; roofr.com/faqs)
- Starts "once your subscription is activated", so it is for subscribers, not Starter users.
- No separate price is listed. Roofr says every subscription includes configuration support, unlimited training and an account manager (PB updates-to-roofrs-pricing...). The FAQ also says "onboarding packages vary depending on your plan" (roofr.com/faqs).
- Flow: welcome email, Account Setup Form, book onboarding call. Account Setup builds the tools in about 5 business days, with a call usually within 7 business days. The whole process takes 2 to 4 weeks.
- Typically up to three 45-minute one-on-one sessions. A Customer Success Manager follows.
- The form asks for Instant Estimator prices by slope, catalog items, templates, recent quotes, and supplier links. With a supplier connected, the team pulls 6 months of orders.
- Weekly group sessions: Start to finish, Stay organized, Production dive, Invoicing and payments, Instant Estimator and Sites, Proposals deep dive.
- Other resources: Academy, Help Center, how-to videos, Masterclass (90+ recordings), Roofr Unlocked Facebook community (HC 16100150).

**Academy** (academy.roofr.com): four courses with 18 lesson videos. The courses are Account Setup and Optimization (about 18 min), Mastering your Instant Estimator, Job Tasks/Attachments/Notes, and Catalog/Proposals/Templates. Academy requires sign-in (academy.roofr.com).

**Where does activation happen? (inference).** The likely aha is "report to signed proposal in minutes". The G2 page leads with this: order a measurement and "instantly convert" to a ready-to-sign proposal (roofr.com/g2). Prerequisites are a catalog and a template, which is why setup is the activation bottleneck. A second aha for lead-gen buyers is the first Instant Estimator lead landing on the board. For subscribers, the activation event is probably the first proposal sent from a template with supplier-priced materials.

## 4. Self-serve versus sales-assist signals

Self-serve:
- Free Starter with no monthly fee, pay per report, 10 free proposals (roofr.com/faqs). "CRM features are already accessible... on the free Starter plan."
- Monthly plans with no contract. Annual about 15% off (HC 15545259).
- Add-ons can be added at any time on any plan (HC 15545259).
- Self-serve setup tools: Jumpstart, setup wizards for AI Receptionist ("less than 10 minutes") and Sites (HC 16538786-ai-receptionist-faq).
- Mobile and Help Center are free.

Sales-assist signals:
- "Talk to an expert" CTAs appear in the FAQ on pricing, onboarding, feature gaps and annual discounts ("Talk to an expert to learn more" repeated across roofr.com/faqs). Instant Estimator: no trial, "talk to an expert" for a demo.
- "Book a call with your Account Manager" ends nearly every feature post. Example: "Not on Elite yet? Book a call with your account manager to upgrade" (PB roofr-q2-recap...; PB job-tagging-in-roofr...).
- Upgrade prompts inside the product: Settings > Subscription is where you "compare plans/pricing, or book a meeting with your account manager" (HC 16164746-how-to-manage-your-roofr-account-settings). Plan-locked roles show per plan (Starter 2 roles, Essentials 3, Scale 6 plus custom) (HC 16101036).
- Early access to features goes through account managers (e.g., Google Calendar, ESX) (PB august-might-be-peak...).
- Promos and free offers: 30-day free AI Receptionist, 1 month free SMS for beta users (PB sms-moves-out-of-beta-in-roofr), roughly 15% annual discount, ESX flat add-on.
- Gap to probe: Starter users get a job board and proposals, but hands-on onboarding starts only at subscription (roofr.com/implementation).

## 5. AI features

**AI Receptionist (beta, add-on)**
- Answers missed or after-hours calls, qualifies the caller, creates a contact and job, books appointments, can quote via the Instant Estimator, transfers to a human on request. Calls have transcripts and recordings (HC 16538786-ai-receptionist-faq; roofr.com/masterclass/ai-receptionist-demo).
- Setup is a wizard of under 10 minutes: voice, business details, service area, hours, area code, team access. Then the owner sets call forwarding with their carrier (HC 16884303-how-to-set-up-ai-receptionist). The number can take hours to arrive.
- Price: first 30 days free, then $99/mo, 200 minutes. No overage billing in 2026 as a launch offer. About 15% off annual. Pricing summary says $85-99 (my reading: $85 is annual).
- Available on any plan. Beta status "will continue through 2026". Pilot of about 30 contractors. In the pilot, most stayed under 200 minutes (more than 90%).
- Limits: appointment logic is "first available" only. English only. No outbound calls ("on the roadmap"). Estimate on a call needs a fully configured Instant Estimator. Product logic: pilot customers were paying $200-$400 a month for point solutions (roofr.com/masterclass/ai-receptionist-demo).
- Error reports go through support, with date, time and caller number.

**Roofr Sites (beta, add-on)**
- AI-generated, hands-off roofing website. Setup imports from an existing site or Google Business Profile. The AI chat edits copy and asks before saving changes (HC 16902065-how-to-manage-roofr-sites).
- Autopilot scans for signals and recommends edits with before/after review. Monthly reports show leads and Google performance. Includes local SEO, forms and Instant Estimator embed (PB this-january-features-so-good...).
- A custom domain is required to publish. DNS is the pain point: a live "publication assist" exists.
- Price: pricing summary says $85-99/mo. Pricing article lists it as an add-on (HC 15545259).

**AI elsewhere**
- Spanish work-order translation is AI-generated with "occasional rough phrasing". Reports attached to the work order stay English (PB new-in-roofr-spanish-work-orders).
- Measurements: the kb describes imagery plus slope data. It shows no machine-learning claims, so "AI measurements" is not a documented product claim. Don't assert one.

## 6. Gaps, friction and rough edges (growth opportunities)

- **Slow first value on Starter.** Reports are estimated at 24h, pitchless reports are possible and not refunded (HC 15555923-pitchless-roofr-measurement-reports; roofr.com/faqs).
- **Report fix-ups go through support.** Wrong address, missing or extra structure, cancel: email or chat (HC 15554491-roofr-frequently-asked-questions). Reports sit in multiple workspaces, which confuses users.
- **ESX limits:** unsupported roof shapes or imagery, cannot be added after delivery, best-effort timing in beta (HC 15525823).
- **Multi-building:** cannot label buildings or create a proposal from the summary (HC 15555258-how-to-use-roofr-s-measurements-page).
- **Catalog friction:** templates do not update retroactively. Edit catalog items, then re-add them (HC 15554491). Supplier setup issues need email with screenshots: missing accounts or branches, "cost not available" from a wrong account number, ABC accounts taking about 30 minutes (HC 15591218-supplier-integrations-faq).
- **Texting and Payments need approvals.** Texting registration takes 1-2 weeks and requires a privacy policy and an optional SMS checkbox on forms (HC 15635297). Payments needs an underwriting application with EIN and voided check (HC 15634989). ACH funds in 5 business days, cards in 2 (HC 15647388).
- **GoodLeap setup is manual:** email GoodLeap for API keys, then wait up to 5 business days for Roofr to connect (HC 15590005).
- **QuickBooks:** one-way, manual export, no Desktop, one company, no payment methods, and Canadian invoices with taxes do not sync (HC 15604731).
- **Zapier is one-way** (Roofr out only). The FAQ admits "Not yet" for some asks and routes to Zapier workarounds (roofr.com/faqs).
- **Job costing limits:** work orders do not feed costs, no automations or calendar link, and per-square pricing gives shallow insight (HC 15648102-job-costing-faq). Invoices and material orders cannot be removed from job costing once added (HC 15648057).
- **Jobs with reports or invoices cannot be deleted**, so teams park them in Unqualified (HC 15554491).
- **Discounts cannot be blocked** per rep, only guardrailed (HC 15589052).
- **Automations:** no mixing AND and OR, so users build two automations (HC 15620961).
- **Calendar guests** cannot auto-add events to their own calendars (HC 15620562).
- **File Manager** cannot edit documents; limits were 2/10/50 files on Pro/Premium/Elite (PB stay-more-organized...).
- **Plan names churned:** Pro/Premium/Elite to Starter/Measure+/Essentials/Scale. Old posts carry disclaimers and features moved between tiers (for example Crews, dashboards).
- **"Onboarding packages vary"** with no published price. The Academy needs sign-in. Quick Launch is mostly video.

## 7. Ten observations for the interview

1. **Pricing re-architecture is the biggest growth lever.** Plans went from Pro $99 / Premium $169 (2025) to Essentials $249 / Scale $349 (2026), with add-ons and annual billing. Premium to Essentials is +47% (my calculation). Ask about price realization, churn after migration and add-on attach (PB updates-to-roofrs-pricing...; HC 15545259).
2. **Starter is the free top of funnel, but proposals are capped at 10.** The cap is the natural upgrade trigger. Ask what share of Starter users hit it (roofr.com/faqs).
3. **Reports are the wedge and the revenue.** $19 per report with a $13 subscriber price, and $109 Measure+ for frequent buyers. This is a usage-to-subscription conversion problem (roofr.com/faqs; pricing summary).
4. **Activation is gated by setup (catalog, templates, supplier).** Roofr uses people (2-4 week onboarding, up to three calls) where product-led setup could scale. Jumpstart is the start of that (roofr.com/implementation; HC 15633652).
5. **The onboarding program only starts at subscription.** Starter users, the biggest funnel, get Academy, Help Center and weekly sessions but no hands-on setup. Test self-serve setup that previews the aha before payment (roofr.com/implementation).
6. **Supplier integrations are the moat and the support burden.** ABC, SRS, QXO give live pricing and ordering, "the only roofing CRM" to go from report to proposal to order. Setup errors route to email, which is a conversion and cost-to-serve target (PB abc-supply-roofr-introducing-real-time-pricing...; HC 15591218).
7. **Add-ons monetize beyond the seat-less plan.** SMS $49, Instant Estimator $125-149, Sites and AI Receptionist $85-99. Since plans give unlimited seats, expansion has to come from modules (roofr.com/faqs; pricing summary). Ask which add-on has the best attach and payback.
8. **AI Receptionist is a strategic bet with a growth shape:** free 30 days, $99, any plan, requires a configured Instant Estimator. That dependency cross-sells Instant Estimator. Question: what is the 30-day to paid conversion, and does call forwarding (a carrier step outside Roofr) kill activation? (roofr.com/masterclass/ai-receptionist-demo; HC 16538786)
9. **Approval-gated products slow time to value.** Payments underwriting (days), Texting registration (1-2 weeks), GoodLeap API keys (up to 5 days) all sit between "buy" and "use". Instrument time to first payment and first text (HC 15634989; HC 15635297; HC 15590005).
10. **Reporting and dashboards are a Scale-only feature, yet lead source and speed to lead are what owners need.** Four dashboards track leads, close rate, speed to lead and lost-job reasons. They could be used as an upsell moment, with a teaser on Essentials (HC 16100150; PB understanding-your-roofing-business-with-roofrs-performance-dashboards). Related: the dashboards depend on clean job data, so adding close-date editing was needed (PB this-september-fresh-features...).

Extra angle: G2 4.9/5 on 40+ reviews and "#1 in Ease of Setup, Use and Admin" give a credible trust asset for acquisition (roofr.com/g2; PB contractors-have-spoken-roofr-tops-g2s-fall-2025-reports).

## Caveats
- Plan assignments after the 2026 rename come from the pricing summary and the help-center plan tables. Blog posts use old names.
- Dates marked "inferred" come from titles and sequence of "coming soon" posts.
- The kb has no documented signup or in-app first-run flow, no usage or conversion numbers, and no in-product upgrade-prompt screenshots.
