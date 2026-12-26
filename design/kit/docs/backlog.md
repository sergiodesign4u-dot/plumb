# Backlog of the system

What the reconciliation of step 6 decided not to add, with the reason and the stage that closes it. Accepted by the owner, 2026-12-25. A stage that closes a row deletes it here.

| What is missing | Where it shows | Why it waits | Who closes it |
| --- | --- | --- | --- |
| Bar of the cookie notice | 7.4, 1 grey page | After the MVP. The two buttons exist | Stage 12 |
| Narrow page with one field | 1.1, 3 grey pages | A composition of field, button and banner, not a component. It has no sheet, so it is not a Form | Stage 12. Stage 09 looked: it stands on one screen, so it is not a pattern |
| Two plans side by side | 6.3, 1 grey page | One place. The paper panel is the nearest relative | Stage 12 |
| Two short statements, such as "SOC 2 Type II: not held yet" | 6.2, 2 grey pages | One place | Stage 12 |
| Look of a value that is not set yet, such as "Price not set yet" | 5.2, 1 grey page | Found by the dry run of step 9. One screen, and it goes when the price is set | Stage 12 |
| One stylesheet instead of 56 requests for a page | Every page | The parts are separate on purpose while the system is built; the product joins them in its build | Stage 13, a line of the handoff |
| Message above the field on sign-in while loading, by rule 8 of the rules of use | 1.1, 1 grey page | The wireframe is frozen and has it under the button. Decided by the owner, 2026-12-26 | Stage 12 |

**Found by the People screen, step 5 of stage 09, 2026-12-26.** The four pages of 5.1 were built from the system alone. Nothing below was drawn on the screen by hand. Priority 1 harms a person, 2 slows them down, 3 is a detail.

| What is missing | What it was needed for | What closes it | Priority |
| --- | --- | --- | --- |
| Row of a member: a role to choose and "Remove" | The row of the registry stands in for it. Between 700 and 1040px the role is cut off, at 900px with no seats left it is not seen at all. A long email without a hyphen makes the page wider than a phone. On a phone one person takes about 220px, the node asks for two lines | Component | 1 |
| Room between a form in one line and the refusal under it | "No seats left" touches the button: 0px | Variant of Form | 1 |
| Names of the controls in a row | Every field is called "Role" and every button "Remove". By ear nobody knows whom they remove | Words in `microcopy.md` | 1 |
| Question before a person is removed | The node asks for a dialog. There is no text and no grey page. Whether "Remove" is red is not decided | State and words | 1 |
| Refusal that belongs to its row | "Dana Reyes has to stay an admin" is cut off by a line and reads as another person | Variant of the row of a member | 2 |
| Heading of a sheet | "Invite someone" and the label under it look the same: 17px, semibold | Variant of Panel | 2 |
| Listing inside a sheet | The table stands 36px to the right of its heading: it keeps the sides of a page | Variant of Listing | 2 |
| Blocked field that the keyboard can reach | Tab skips the blocked role and "Remove", so the reason is not heard there. The button has such a look, the field has not | State of Field and Select | 2 |
| Answer after an invitation is sent or a role is changed | The toast exists, its words do not | Words in `microcopy.md` | 2 |
| Error of the email: empty, wrong, already invited | An empty invitation is sent. The look of an error exists, the words do not | State and words | 2 |
| Seats in sight while inviting | The node wants the number at that moment. On a phone it stands about 780px lower | Order of blocks in the node 5.1 | 2 |
| Mark of a person who has not come yet | The email starts to the left of the names above it | Variant of Owner's mark | 3 |
