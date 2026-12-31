# 5.1 and 5.2, the workspace shell

**Pages:** Workspace and people, Plan and seats · **Type:** page · **Nodes:** 5.1, 5.2 · **Scope:** ПОТІМ · **Group:** pages

**Two nodes, one shell, one specification.** This is the reuse decision the stage names for a private multi-section zone, and it is applied here rather than rediscovered: cluster 5 is two sections of one settings surface, not two pages designed twice.

**Both nodes carry "no job" in the traceability matrix, and both keep it.** 5.1 serves tenancy and 5.2 hangs off a business model hypothesis that is still open. Neither gained a job by being written up.

**In the MVP there is nobody to do this but us.** Plumb creates the first workspace on request and adds its domain then, decided 2026-12-26. Self-serve sign-up stays outside the MVP.

---

## Purpose and jobs

**Purpose.** Let the workspace hold people, and let somebody see what is being paid for.

**Jobs served: none, in either section.** Recorded as an honest empty row rather than filled with a tick.

## URL and breadcrumbs

- **URL:** `/settings/people` and `/settings/plan`
- **Breadcrumbs:** Settings > People, Settings > Plan
- **Indexation:** `noindex`. Private

## The domain half is missing here, and it is named rather than filled

**No competitor exposes a settings screen without an account**, and this stage does not log in. So the bank's comparison column for this type holds a **barrier** rather than a comparison, and the composition below rests on craft references plus our own decisions.

**What that costs:** nothing about density, defaults or behaviour under load in a real data-team workspace is known here. Stage 04 should treat this composition as structure and not as evidence.

## Content blocks, mobile-first priority

**The shell:** a settings sidebar with exactly two items, and a main panel. At 360 the sidebar becomes two links above the panel.

### 5.1, people

| # | Block | Note |
| --- | --- | --- |
| 1 | **Invite row**: email plus role, one action | Two fields, one action |
| 2 | **Members table**: person, role, status, and **the role is changeable in the row** | The control was missing until stage 04. See below |
| 3 | **Seats used and available** | **The join to 5.2.** See below |

### 5.2, plan and seats

| # | Block | Note |
| --- | --- | --- |
| 1 | **Seats used and available** | The same component as 5.1 block 3 |
| 2 | **What a seat costs** | Blank until the pricing decision, and that is stated |
| 3 | **What is not charged for** | Readers, and the metric count |
| 4 | **The number of seats, and it is changeable here** | The control was missing until stage 04. See below |

### Two controls were promised by a refusal and existed nowhere, found at stage 04

**A blocking message has to name an action that exists.** The wireframes rendered both refusals and both pointed at nothing.

| The refusal | What it told the person to do | What existed |
| --- | --- | --- |
| **The last administrator** cannot be removed | Make somebody else an administrator first | **No screen in the product could change a role.** The members table showed roles as text |
| **No seats left** | Change the number of seats on plan and seats | **Node 5.2 had no seat control.** It showed a count and a price that is not decided |

**Both are repaired here rather than in the wireframe**, which is why a wireframe may not invent: the missing control was a hole in this node, and drawing one in a screen would have hidden it. The role becomes a control in the member row, and the seat count becomes a control on 5.2 beside the counter it already carries. Neither is new surface: both sit inside blocks that already exist.

**The rule this leaves behind is worth more than the two controls:** an inline refusal is only honest when the remedy it names is reachable from the screen the person is on, or from one named route away. A refusal pointing at nothing is worse than no refusal, because it moves the failure from the product to the person.

### Block 3 of 5.1 is where the two sections are actually one

Supercut shows seats beside the member list. **We take that, and for us it is structural rather than convenient:** our model charges for people in the workspace and not for readers, so **the seat count has to be visible at the moment somebody is added**, or the price is discovered on an invoice a month later.

### Roles, and the one that does not exist

Secoda's pricing page lists viewers, editors and admins, with viewers unlimited on every tier.

**Ours is narrower: there is no reader role at all.** A reader has no account, so they cannot be a member of anything. **The roles in this workspace are the ones that write**, and that is a direct consequence of the card being readable at a permanent URL with no account.

**What each role may do, decided 2026-12-30.**

| Right | Analyst | Admin |
| --- | --- | --- |
| Define, edit and delete a metric | Yes | Yes |
| Choose another owner of a metric | Yes | Yes |
| See the sources and their state | Yes | Yes |
| Connect, change and delete a source | Yes | Yes |
| Invite and remove people, change roles | No | Yes |
| Change the number of seats | No | Yes |

**An Analyst manages sources too**, as nodes 3.1 and 3.2 say. The owner, 2026-12-30.

**An Analyst has no way into People and Plan and seats,** decided 2026-12-30: the account menu does not name them, and a direct link opens the registry. An Admin sees both.

**The owner of a metric is changed on its form**, node 4.7, by any Analyst or Admin. So a metric whose owner has left does not wait for an Admin.

### The rule taken from a craft source, and it is a rule rather than a message

Butter shows an error toast: you cannot remove the last admin. **We take the rule and refuse the toast.** A workspace with no administrator is unrecoverable, so this is **inline and blocking** at the point of the action, per node 0.3: what belongs to the thing on screen stays on screen.

### What is refused

| Refused | Why |
| --- | --- |
| **Per-permission options inside the invite dialog** | Row level permissions are out of scope by the brief, and a permission matrix here would promise them |
| **A 2FA status column** | **We do not hold the identity.** SSO means 2FA is the provider's business, and reporting a status we do not own is a claim we cannot stand behind |
| **A third settings section** | Two intents, two items. A third would be invented from other people's menus |

## Components and variants

| Component | Variant | Note |
| --- | --- | --- |
| **Settings shell** | Sidebar with two items, main panel | **Canonical, defined here.** The only private multi-section zone in the product |
| Members table | Person, role, status | Not the listing component from node 4.1: that one carries state and age, and this one carries people |
| Invite row | Email plus role select | Inline, not a dialog |
| Seat counter | Used and available | Shared by both sections |
| Confirm dialog | Destructive, from node 2.8's canonical dialog | Removing a member |

## States

| State | What happens |
| --- | --- |
| Default | Members listed, for an Admin |
| **An Analyst on a direct link** | Goes to the registry, 4.1. The same for 5.2. No page of refusal |
| **The last administrator** | Removal **and a change of their own role** are blocked inline, with the reason, before the action. The second half was added 2026-12-24: both end in a workspace nobody can run |
| **Removing a person who owns metrics** | Allowed. The question says how many metrics they own. Cards keep their name until an Analyst or an Admin chooses another owner. Owner, 2026-12-30 |
| **Removing a person** | "Remove" asks first, in the dialog of node 2.8, by name |
| **A role is changed** | At once, in the row. The answer stands over the table |
| **An admin gives up their own rights** | Asked first, in the dialog of node 2.8: "Make yourself an Analyst?" The way back needs another admin. Then the registry, 4.1, with "You are now an Analyst." The button is not red, because nothing is deleted. Owner, 2026-12-31 |
| **An address that cannot be invited** | One line under the field: empty, not complete, already invited, or already a member |
| Invitation pending | The row exists with its status, and it is not a second list. "Invitation sent to sam@northwind.com." answers every invitation, the one that takes the last seat too |
| **An invitation is canceled** | The row goes, the seat is free, and the answer stands over the table: "Invitation to sam@northwind.com is canceled." Owner, 2026-12-30 |
| No seats left | Stated at the invite row, not at submission |

## Filters and facets

**None.** A workspace of one to five analysts, per the persona, is a list nobody filters.

## Primary call to action

**Invite** on 5.1. **None on 5.2** until there is something to buy.

## Emotional support

**Nothing from the emotional and social table lands on either section.** Fourth analyst-side surface in a row to say so, and the pattern was already recorded at node 1.1.

## Responsive

**360:** the two section links above the panel, the invite row stacked into two fields, the members table as rows of two lines. **Wide:** sidebar beside the panel, the table as a table.

---

## SEO block

**`noindex`, no schema, no SEO text.** Private, and it names the customer's employees.
