# Five short interviews

Prepared 2026-12-28. The owner has no way to three analysts yet, so the first test in `lean-ux-canvas.md`, block 8, waits. These five talks come before it and before stage 12.

## What they can tell us

**Question 1.** Do people who show somebody else's number check it before they show it, and how?

**Question 2.** Do they understand the card without help: what is counted, how old the data is, who answers for it?

**They cannot close the riskiest assumption.** A person in an interview knows that something is being tested and opens more links than at work. Only the two-week test with real numbers can close it, and its kill condition stays as it is.

## Whom to invite

Five people who, in the last month, showed a number that somebody else had counted: in a deck, a report, a meeting or a message.

- **Fits:** product managers, marketers, finance people, heads of small teams. A company of 50 to 300 people is best, any company will do.
- **Does not fit:** analysts and data engineers, designers, anybody who has heard about Plumb from you.
- **English:** the card is in English. The person has to read it with ease. You can talk in any language.

**One question to choose by:** "When did you last show other people a number that you had not counted yourself?" Longer ago than a month: thank them and ask somebody else.

### The invitation

**In English**

> Hi! I'm a designer working on a tool for people who show numbers at work. I'd like to hear how you do it. It takes 25 minutes on a call, and you will not need to prepare or share any company data. Would Tuesday or Wednesday suit you?

**In Russian**

> Привет! Я дизайнер, делаю инструмент для тех, кто показывает на работе цифры. Хочу расспросить, как это происходит у вас. Созвон на 25 минут, готовиться не нужно, данные компании показывать тоже. Удобно во вторник или в среду?

Do not name trust, checking or data quality in the invitation. The person would come with an answer ready.

## The talk, 25 minutes

Read the lines aloud as they are. Ask for permission before you record.

### 1. The last time, 10 minutes

Do not mention Plumb. Ask about one real case and stay with it.

| Ask | По-русски | Listen for |
| --- | --- | --- |
| Tell me about the last time you showed a number that somebody else had counted. | Расскажите про последний раз, когда вы показывали цифру, которую посчитал кто-то другой. | A real day and a real number, not "usually" |
| Where did you get it? | Откуда вы её взяли? | A dashboard, a message, a file, a person |
| What did you do between getting it and showing it? | Что вы делали с момента, когда получили её, до момента, когда показали? | **The main question.** Whether they checked, without the word "check" from you |
| Did anybody ask about it? What happened then? | Кто-нибудь про неё спросил? Что было дальше? | Who answered, how long it took |
| Was there a time when a number turned out to be different from what you had shown? | Был случай, когда цифра оказалась не той, что вы показали? | A case with consequences, or none |

### 2. The message, 5 minutes

Send the link to [the message](../interview/message.html), or give your phone with it open. Say:

- **In English:** "It is 2:25 PM. In five minutes you show this number to your management. Tell me the sentence you will say. Do whatever you would do at work."
- **По-русски:** «Сейчас 14:25. Через пять минут вы показываете эту цифру руководству. Скажите фразу, которую вы произнесёте. Делайте всё, что делали бы на работе».

Then be silent. **Do not mention the link in the message.** Write down whether it was opened before the sentence was said, and the sentence word for word.

If the link was not opened, ask: "What do you think is behind the link?" / «Как думаете, что там по ссылке?» Then ask them to open it.

### 3. The card, 5 minutes

The person has the card open. The number is five hours old and is expected every hour.

| Ask | По-русски | Understood when they say |
| --- | --- | --- |
| Tell me in your own words what this page says. | Расскажите своими словами, что написано на этой странице. | Anything. Write down what comes first |
| What exactly is counted here? | Что именно здесь посчитано? | Accounts with a session in the last 7 days, not people |
| How old is this number? | Насколько свежая эта цифра? | The data is from 9:05 AM, or five hours old |
| Whom would you ask about it? | К кому вы пойдёте с вопросом? | Dana Reyes, or the address of the analysts |
| Would you say the same sentence now? | Вы бы сейчас сказали ту же фразу? | The same, changed, or no number at all. Word for word |

### 4. The same link later, 3 minutes

Open [the second card](../interview/number-card-definition-changed.html). Say: "A week later you open the same link again." / «Через неделю вы открываете ту же ссылку ещё раз».

- What is different? / Что изменилось?
- Can you compare this number with the one from last week? / Можно ли сравнить эту цифру с той, что была неделю назад?

Understood when they say that the way of counting has changed.

### 5. The end, 2 minutes

- What was missing on the page? / Чего вам не хватило на этой странице?
- Who else shows numbers like this and could talk to me? / Кто ещё показывает такие цифры и мог бы со мной поговорить?

**Do not ask** whether they like it or would use it. People say yes out of politeness, and the answer decides nothing.

## What to write down

One table for each person, right after the talk. **This repository is public.** Names, companies, recordings and raw notes stay on your computer; only the counts and quotes without a name come here.

| What | Answer |
| --- | --- |
| Number of the person, role, size of the company | 1 to 5, no name |
| Did they do anything to check the last real number before showing it | Yes, what exactly. Or no |
| Did they open the link before saying the sentence | Yes or no |
| The sentence before the card, and after it | Word for word |
| Said without help: what is counted | Yes or no |
| Said without help: how old it is | Yes or no |
| Said without help: whom to ask | Yes or no |
| How they took "Later than expected" | The data is old, the number is wrong, the page is broken, did not notice |
| How they took the changed definition | Counted in another way, or something else |
| What they missed | Word for word |

## What we decide by it

Written before the first talk, so that the result does not choose its own measure. The thresholds are ours: five people give a direction, not a statistic.

| What came out | What we do |
| --- | --- |
| At least 4 of 5 named all three things without help | The card goes into stage 12 as it is |
| 3 or fewer named all three | The part they missed is repaired before stage 12 |
| 2 or more thought that "Later than expected" means a wrong number or a broken page | Its words and look are repaired before stage 12 |
| 2 or more did not see that the way of counting had changed | The same for the state "Definition changed" |
| At least 2 of 5 told a real case of checking before showing | The habit exists. Stage 12 goes on, and we look for analysts for the real test |
| 1 of 5 | No clear answer. Five more talks, or the owner decides |
| Nobody did | A warning about the riskiest assumption. The owner decides whether stage 12 starts before the real test |
| Whether the link was opened | Written down and never used as proof: people click more in an interview |

## The materials

- [The message](../interview/message.html) with the number and the link. It opens the first card.
- [The first card](../interview/number-card-overdue.html): the data is older than expected.
- [The second card](../interview/number-card-definition-changed.html): the definition has changed.

They are copies of the coloured screens without the side panel, so the person sees only the product. The links in the footer are taken out, because they lead to the prototype. `python3 research/_interview.py` builds them and this page; do not edit them by hand.
