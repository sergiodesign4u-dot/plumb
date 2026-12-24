# Critique, stage 05 step 8

Two instruments, read independently, merged after both were complete. Codex read the source, read-only. Claude read the rendered pages at 360 and 1280 and the tone of each state.

**Codex was run three ways, and the first run is a warning.** One broad prompt over 53 files returned one finding and zeros everywhere else, on text where defects were already known. Three narrow prompts over a flattened list of every visible line (1271 lines) returned 18. A clean result from a broad prompt is not evidence of a clean product.

## Summary by class

| Class | Found | Found by | Fixed | Withdrawn at verification | Deferred |
| --- | --- | --- | --- | --- | --- |
| A term not from the vocabulary | 2 | Codex | 1 | 1: "registry" stands in the prototype route row, which is not product text | 0 |
| One thing named two ways | 1 | Codex | 1 | 0 | 0 |
| Something banned got through | 20 | Codex 13, Claude 7 | 7 | 13: route rows and state switches of the prototype. The flattened list given to Codex should have left them out | 0 |
| The tone of a state breaks its rule | 2 | Codex | 2 | 0 | 0 |
| A page contradicts itself, or claims what nothing supports | 3 | Claude 2, Codex 1 in the second pass | 3 | 0 | 0 |
| SEO limits of the node | 1 | Codex | 0 | 0 | 1: two H1 in the source of the search page. Only one is ever visible, and it is markup, which this stage does not change |
| The string breaks the layout | 1 | Claude | 1 | 0 | 0 |
| A string that no screen carries | 9 | Claude | 9 written | 0 | The screens themselves are not drawn |

## The findings

| # | Where | As it was | As it is now | Found by | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | `product-page`, `product-page-card-down`, `cookie-notice` | Open a real number card at its permanent link. | Open an example card at its permanent link. | Codex | Fixed |
| 2 | `metric-registry-empty` | Metric name | Name | Codex | Fixed |
| 3 | `terms` | The finished terms will appear on this page. | To ask about them, write to support@plumb.app. | Codex | Fixed |
| 4 | `trust-security`, `trust-security-document` | No details needed. Not published yet. | Not published yet. To ask about it, write to support@plumb.app. | Codex | Fixed |
| 5 | `trust-security`, `trust-security-document` | SSO over OIDC and SAML: in the product today | Sign-in: SSO over OIDC and SAML | Claude | Fixed. The same page says the provider is not chosen yet |
| 6 | `trust-security`, `trust-security-document` | Our completed security questionnaire | Security questionnaire | Claude | Fixed. Nothing in the project says it is completed |
| 7 | `workspace-invitation-pending`, `workspace-no-seats` | Cancel invitation | Cancel | Claude | Fixed at the second attempt. "Cancel invite" still wrapped at 1280 |
| 8 | `trust-security`, `trust-security-document` | There is no cached copy to leak and no export to secure. | removed | Claude | Fixed |
| 9 | `trust-security`, `trust-security-document` | Plumb keeps no passwords, so there is no password here to steal. | Plumb keeps no passwords. | Claude | Fixed |
| 10 | `trust-security`, `trust-security-document` | Certifications, including the one we do not have yet | Certifications | Claude | Fixed. The missing SOC 2 was said four times, now twice |
| 11 | `trust-security`, `trust-security-document` | There is no SOC 2 Type II report to request, because we do not have the certification yet. | removed | Claude | Fixed, one paragraph gone |
| 12 | `trust-security`, `trust-security-document` | The address is always open and there is no form to fill in. | removed | Claude | Fixed |
| 13 | `support-sent` | Nothing else is needed from you. | removed | Claude | Fixed |
| 14 | `error-500` | so this page has no older number to show | removed | Claude | Fixed |
| 15 | `metric-registry-search` | Two H1 in the source | unchanged | Codex | Deferred to the build |
| 16 | 9 undrawn states | no words existed | written in `microcopy.md`, "States with no screen yet" | Claude | Words ready, screens not drawn |

## The second pass

Codex again, read-only, over the 11 edited pages (341 visible lines, prototype rows left out this time). Claude again in the browser, all 53 pages at 360 and 1280.

| # | Where | As it was | As it is now | Found by | Status |
| --- | --- | --- | --- | --- | --- |
| 17 | `trust-security-document` | The two open documents are listed below and need no details from you. | removed | Codex | Fixed. The list right under it says both are not published yet |
| 18 | `workspace-invitation-pending`, `workspace-no-seats` | Cancel invite | Cancel | Claude | Fixed. The first repair of finding 7 did not hold |

After it: no horizontal scroll, no page errors, one visible H1 on every page, no button on two lines.


## The stage contract, line by line

A separate table on purpose. Both instruments read what exists, so a step that never happened is invisible to them.

| Line of the contract | Verdict |
| --- | --- |
| Entry gate: every input file present before step 1 | Done |
| The question about an existing brand voice asked before the principles | Done. There is none, and the owner asked for an own voice |
| Inventory in two sections, unique strings, counted, global strings from `_nav.js` | Done |
| Every principle has a rule, an example, a counter-example and a source | Done, 4 of 4 |
| Tone by phase carried over from the CJM, with the lowest point of the curve marked | **Not done as written.** No emotion was ever measured, so the phase with the strongest evidence is marked instead |
| Competitor language written into the research | Done, 13 pages read. Two could not be opened |
| One primary action per screen checked | Done. Two real cases repaired in the button style, after the IA |
| The sample accepted on the screen at 360 and wide, headings and buttons read aloud | Done, except that nobody outside the project read them |
| Global strings rewritten before the fan-out | Done |
| Coverage closed with a number | Done, 21 screens and 53 pages |
| Only text changed | **Not entirely.** One line added on the connect-source page, one on the owner-only card, one paragraph removed on the trust page, two button styles |
| SEO strings synced back to the IA nodes and their renders | Done |
| Second pass over the touched screens | Done |
| A before and after pair from the layout class at 360 | **Not done at 360.** The only such defect left in the product appeared on the wide screen, so the pair is at 1280 |
| Words tested on a real reader | **Not done.** No interview exists |
