# Roofr signup and onboarding walkthrough (2026-12-21)

Test account made in Eugene's Chrome for interview prep. Google signup with eugene.segal.pm@gmail.com. Company "Segal Test Roofing" (a test, not a real business). Team id 587048. Plan: Starter ($0).

## Before signup

- Chrome was already signed into an older Roofr account ("test", evgeny.shigol@gmail.com, team 586656, Starter, onboarding done, one "New York, NY" lead made about 16 hours earlier). With that session live, app.roofr.com/register just redirects to the dashboard. I logged that account out to sign up. To get back in, log in again at app.roofr.com.
- Every "Start for free" button on roofr.com/pricing goes to roofr.com/register or app.roofr.com/register.

## Signup flow, in order

### Screen A: "Register for Roofr"
- Subtitle: "Get fast and accurate roof measurements and signature-worthy proposals."
- Field: "Work email" (placeholder name@company.com), button "Continue".
- Or "Register with Google".
- I picked Google. The email path's steps 1 to 3 were skipped, so I did not see them. They probably cover email, a password, and maybe email verification. Not checked.

### Screen B: Google account chooser and consent
- Google shared only name, profile picture and email address with "Roofr Inc".
- No password, code or 2FA was asked.

### Screen C: "Continue to Roofr"
- "By continuing you agree to submit the following information for Roofr to create an account."
- Shows name and email.
- Checkbox (required): "I agree to Roofr Terms of Service and Privacy Policy." Button "Next".

### Screen D: Step 4 of 5, "Tell us about yourself"
Subtitle: "We've seen a thing or two, and we want to make sure you get the most out of the platform"

Fields appear one at a time as you fill them in.

1. First Name* (prefilled from Google: Eugene)
2. Last Name* (prefilled: Segal)
3. Phone* (required, placeholder "(123) 456 7890"). No SMS check. I used a fake 555 number: (512) 555-0147.
4. Checkbox, not required, unticked by default: "By checking this box, you confirm you want to hear from Roofr with information about products, services, or special offers that we think may be of interest to you... (read more)". The field name is allow_sms_marketing. Left unticked.
5. "What best describes the work you do?*" Dropdown:
   - Roofing business owner (chosen)
   - Roofing sales leadership
   - Roofing sales rep
   - Roofing administrator
   - Roofing subcontractor
   - Insurance adjustor
   - Homeowner
   - Other (shows an "If selected 'other'" text box)
6. "Which of Roofr's tools are you interested in?*" (Select all that apply). Tiles:
   - Measurements (chosen)
   - Quotes/Proposals (chosen)
   - CRM (chosen)
   - Job tracking (chosen)
   - Lead Capture
   - Invoicing
   - Material orders
   - Payments (the field behind it is named interested_in_financing)
   - Roofr Sites
   - AI Receptionist
   - Not sure yet
7. "What tools have you used before?*" (Select all that apply). Tiles:
   - Measurements (chosen)
   - Quotes/Proposals (chosen)
   - Invoices
   - Leads
   - CRM (chosen)
   - Job tracking
8. Branch: if Quotes/Proposals is picked in Q7, you get "Which other Quotes/Proposal software have you used before?" Dropdown:
   - CRM Proposal tool
   - Sumo Quote
   - Google Doc/Sheets (chosen)
   - Word Doc/Excel
   - Other (plus a free-text box)
9. Branch: if CRM (and probably Job tracking) is picked in Q7, you get "Which other CRM/Job tracking software have you used before?" Dropdown:
   - Job Nimbus (chosen)
   - Job Progress
   - Acculynx
   - Custom Build
   - Other (plus a free-text box)
10. "How did you hear about us?" Free text, optional. I typed "Google search".

Button: "Continue".

### Screen E: Step 5 of 5, "Tell us about the company"
Subtitle: "This gives Roofr's Success Team a headstart so they can provide the best support for your team."

Fields also appear one at a time.

1. Company name* = Segal Test Roofing
2. Business address* (Google Places autocomplete; you must pick a suggestion) = 100 Congress Ave, Austin, TX, USA (a public commercial address)
3. "What year was your current roofing company founded? (Please enter a number)*" = 2019
4. "Which best describes the work you do?*" (Select all that apply). Tiles:
   - Residential retail (chosen)
   - Residential insurance (chosen)
   - Commercial retail
   - Commercial insurance
   - None apply
5. "How many office staff work at your company? (This does not include production crews. Please enter a number)*" = 3
6. "What was your company's revenue in the last 12 months?" Dropdown, optional:
   - <1M (chosen)
   - 2M-5M
   - 6M-10M
   - 11M-15M
   - 16M-20M
   - >21M

Buttons: "Back", "Create Account".

Count: about 16 questions across steps 4 and 5, 12 of them required. Then the account exists. There is no product setup wizard after that.

## First screen after signup

- Lands on the **Jobs board** (Board view), not Home. Stages: New lead, Appointment scheduled, Proposal sent/presented, Proposal signed, Pre-production, Production, Post-production, Payments/Invoicing.
- One empty-state card in the New lead column: "💡 Start here. Order your first report to unlock Roofr CRM! Click the 'New' button to discover more or click the button below." Button: "Order your first report".
- No checklist, no progress bar, no welcome video, no plan or trial banner.

## Home (empty state)

- "🌞 Afternoon Eugene, welcome home"
- "Your jobs: Some of your jobs may need a follow-up". Four tiles at 0: Unactioned leads, Unopened sent proposals, Unsigned viewed proposals, Overdue invoices.
- Calendar for today with a "Google Calendar New! Sync your Roofr jobs with Google Calendar and stay on top of every appointment." prompt (Connect now / Maybe later). Not connected.
- "Your tasks" (no urgent tasks, no upcoming tasks).
- "Recent job updates" with quick filters (Job stage updated, Notes, DIY Reports, Roofr Reports, Proposals, Material orders, Emails, Texts, Events).
- No "getting started" checklist anywhere.
- The "New" menu holds Job ("This will create a card on the CRM board"), Report ("Get a measurement report in hours"), Proposal ("Convert reports into customer proposals"), Contact, and Task.

## First-value path: ordering a report (stopped at payment)

1. "Order Roofr Report" dialog: Job address (autocomplete), then an optional Job name. Continue.
2. "Confirm roof location": satellite map with a pin, a "Multi-building" toggle, and Confirm.
3. "Secondary structures: Which additional secondary structures do you want measured as part of this report? E.g. garage, shed". Options: All / Some / None, plus a Note box. I picked None.
4. "Confirm your purchase":
   - Roof measurement report $19.00
   - ESX report file (checkbox, off; the pricing page says $12)
   - Material calculations: "First one on us!"
   - Waste recommendation: "First one on us!"
   - Guaranteed delivery within 2 hrs: "First one on us!"
   - Total $19.00. "No payment methods available". Button "Add payment method".
   - Upsell: "Subscribe to the Roofr Measurements+ add-on and save on this order. Subscribe now".
   - I closed it without paying.
5. Side effect: just entering an address created a job card ("1100 Congress Avenue, Austin, TX 78701") in New lead, even though nothing was paid. Next time the Jobs board loaded, a tour popup said "You've created your first job in Roofr CRM! 🤘 Now you can manage your jobs from measurement to payment directly within Roofr." with a Next button. Escape closed it, so I saw only its first step. The old "test" account's "New York, NY" lead was likely made the same way.

## Plans, paywalls and upgrade prompts seen in the app

From Settings > Subscriptions (monthly prices; annual saves 15%):

- Current: **Starter**, "$0 / mo · No upfront fees". $19 reports with 24 hr delivery, 1 basic job board, 10 trial proposals and invoices, material ordering and supplier integrations.
- **Measure+**, tagged "Recommended for you" (probably from the onboarding answers). $109/mo for 6 hour delivery; the 2 hour option goes up to $169 per roofr.com. $13 reports ("save 32%"), ESX $10 each, your logo on reports, unlimited users.
- **Essentials** $249/mo: 2 hour Measure+ included, 1 flexible job board, unlimited proposals, invoices and work orders, card and ACH payments.
- **Scale** $349/mo: 7 customizable job boards, custom tags and work types, performance dashboard, crew management (plus QuickBooks and role permissions per the site).
- Add-ons: AI Receptionist $99/mo, Instant Estimator $149/mo (any plan), SMS $49/mo (Essentials and Scale only), Roofr Sites $99/mo.
- A soft sales prompt: "Not sure which plan fits your needs best? Talk it through with a Roofr specialist... No pressure to switch today." with "Book a 15 minute call" and "Not now".

Gates I saw on individual pages:

- Proposals: "Free trial: You can send/download 10 proposals. You have access to our proposal feature as part of your free trial. Upgrade anytime to keep sending proposals without limits." Buttons: Upgrade and Create proposal.
- Performance: fully locked behind Scale. "See exactly what you're earning. The data that separates six-figure roofers from everyone else..." Tabs: Job report, Lead performance, Team performance, Lost jobs.
- Instant Estimator: a sales page with "Add to Plan", "Book a call" and "View sample". It also showed a stray modal: "Request sent to team owner. Another team member have already notified your team's account owner about this feature." This is wrong for a one-person account that is its own owner, and the grammar is off.
- The sidebar shows an "Upgrade" link. AI Receptionist and Roofr Sites are tagged Beta.

## Adding a team member

- Settings > Team: "Invite your team members. Collaborate on projects with full control over who has access."
- Blocker card: **"Add payment method to enable invitations. This is mandatory before you can invite team members."** with "Add now".
- So you cannot invite anyone without a card on file, even though Starter advertises "Unlimited users". I did not add a card.

## Friction points a growth PM would flag

1. **Activation needs a card.** The only "Start here" step is a $19 purchase. There is no free first report and no sample report to explore; only the add-ons inside the first report are free ("First one on us!"). The card wall stops activation for anyone just looking around.
2. **The team-invite wall** ("payment method mandatory") cuts off the viral loop and contradicts "Unlimited users" on the free plan.
3. **"Unlock Roofr CRM" copy says the CRM is locked**, but entering an address creates a job anyway. That mixed message may suppress CRM exploration.
4. **Ghost jobs.** Leads made from report attempts that were never paid sit in "New lead", and the tour celebrates a "first job" the user never meant to create.
5. **The signup form is long**: about 16 questions and 12 required, including phone, address, founding year and staff count, before any value. Most of it serves sales qualification (revenue, staff, prior tools), not personalizing the product. Only "Recommended for you: Measure+" showed any use of the answers.
6. **No setup checklist** or getting-started guide on Home after signup. The empty state is four zero tiles plus a Google Calendar prompt.
7. **Phone is required with no check**, so fake numbers get through and sales data quality suffers. The SMS-marketing consent box sits right under phone, which is the right legal default (unticked) but is easy to tick by mistake.
8. **Revenue buckets have gaps** (<1M, then 2M-5M, 6M-10M): a $1.5M or $5.5M roofer has no answer. The field is optional.
9. **The "Payments" interest tile maps to a "financing" field** behind the scenes, which would muddy any interest analysis.
10. **The first landing page is the Jobs board**, not Home. The friendly "welcome home" page is one click away.
11. **The Instant Estimator "Request sent to team owner" modal** shows up wrongly for a solo owner.
12. **The Google path skips steps 1 to 3** ("Step 4 of 5" at first view), which is good for speed but feels odd: the progress bar starts nearly full.

## What I did not do, and why

- No card, payment or purchase. Stopped at "Add payment method" for the $19 report and on the Team page.
- No invites, emails or SMS sent. No integrations connected (Google Calendar prompt left alone).
- Did not see the email-signup steps 1 to 3 (used Google).
- Saw only the first step of the "first job" product tour (Escape closed it).
- Logged out the older "test" Roofr account (evgeny.shigol@gmail.com) to make this one. Chrome is now signed into the new Segal Test Roofing account.
- Fake test data entered: phone (512) 555-0147, business address 100 Congress Ave Austin, job address 1100 Congress Ave Austin (the Texas Capitol, a public building).
