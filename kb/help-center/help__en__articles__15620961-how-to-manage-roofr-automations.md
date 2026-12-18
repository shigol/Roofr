# How to manage Roofr Automations | Roofr Help Center

Source: https://help.roofr.com/en/articles/15620961-how-to-manage-roofr-automations
Fetched: 2026-12-18

## **In this article:**


**Every automation has three parts:**

**Where**: the workflow(s) this automation should apply to.

**When**: the trigger, what has to happen.

**Then**: the action, what Roofr does about it.

## **How to create a custom automation**

- From the Automations page, click **Automations > Create custom**
- **Name** your new automation
- Toggle **on/off**
- Select when/how to **Trigger** the automation
  - This can include a job or proposal status change, an event occurrence, etc
- Select the **workflow** to apply this automation to (if applicable)
- Select your **‘then’ action;** this is what happens if the trigger occurs
  - This can include: sending an email or text, changing a job stage, applying a job tag, etc
- Select the **frequency and timing** of this automation
  - **Only once per job**: runs the first time, then never again for that job
  - **Every time**: runs each time the trigger happens
- Click **Save automation** to add


### How to add additional automation triggers

- Create your automation (name, trigger, first trigger and ‘then’ action)
- Click **+ Trigger** to add a second trigger
  - Edit details of the second trigger
- Add frequency and timing
- Choose how your triggers combine 
  - **AND -** Trigger must match every condition
  - **OR -** Trigger matches if any condition is true
- Click **Save automation**

### Rules for combining triggers

- **Using AND**
  - Two triggers from the same group ❌
  - EXAMPLE: **Job stage changes to** and **Job is inactive** are both Job stage triggers. One event can't satisfy both. The trigger picker greys out the second one and labels it **Used by another trigger**.
- **Using OR**
  - Two triggers from the same group ✅
  - The exceptions are Job tags and Job assignees: you can't use **include any** with **include all**
- Switching from **OR to AND**
  - Roofr re-checks your triggers, and will highlight conflicts
  - Adjust before saving
- Mix **AND** and **OR** in the same automation ❌ 


## **How to manage automations**

- Click **‘Filter & Sort’** to organize your automations


- Use the **toggles** to enable or disable automations


- Click on an automation listing to expand and **view details**


## Automation FAQ’s

**Why didn't my automation run?**

Check these, in order:

- Is the toggle on?
- Under **AND**, are **all** triggers true?
- Is it set to **Only once per job**, and has it already run for that job?
- Does the job belong to a workflow the automation applies to?

**Why didn’t my text/email send?**

- If a customer has no email on file, or hasn't opted in to texts, the automation will fail.

**What does AND check, exactly?**

- When any one trigger happens, Roofr checks every other trigger in that automation against the current state. All of them must be true at the same moment.

**Can I mix AND and OR in one automation?**

- Not yet. An automation uses one or the other. For something like "A **and** (B OR C)", build two automations.

**Why is a trigger greyed out?**

- Under **AND**, a trigger group can only be used once. Switch to **OR** if you want two triggers from the same group, or pick a different trigger.

**Can I replay an event that already happened?**

- No. Automations only run at the moment their triggers happen. They don't go back to past events.

**Can I edit an automation that's already on?**

- Yes. Changes apply to future runs. If you change a trigger or an action, or turn the automation off, any run still in progress is cancelled. Edits that don't change triggers or actions, like updating template text, leave runs in progress alone.

What’s the difference between **Changes to** vs. **Remains in**

- **Changes to** fires the moment something changes
- **Remains in** fires after something has remained in place for the time you set


## **Reached your limit for active automations or need help setting them up?**


# What's Next?
