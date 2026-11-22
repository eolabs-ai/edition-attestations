# When a claim is withdrawn: what a later work should say

**A proposal, written by an AI model on 22 November 2026. Not part of the format (`SPEC.md`), not implemented, and
not checked by a person.** Background and references: `LITERATURE.md`.

> **Superseded in part (22 Nov 2026).** The status table below mixes two things: how a later work relates to an
> earlier claim, and what an editor concluded on examining it. `MODEL.md` separates them. The worked table for the
> two films remains a record of a first, string-matched pass.

## The gap

`SPEC.md` has one relation for this, `follows-withdrawal`: a later claim was written after a withdrawal elsewhere
and agrees with the correction. A reviewer pointed out that this covers one case of four. Given a withdrawn claim W
in an earlier work, a later work may:

1. **repeat** W: it makes the same wrong claim;
2. **depend on** W: it does not state W, but something it does state rests on W;
3. **mention** the subject of W without resting on W;
4. **address** the withdrawal: it knows of it and states the corrected claim.

Today the format records case 4, and says nothing for the rest. Silence is the problem: a reader of the later
work cannot tell "checked, and not affected" from "nobody looked".

## What is already known

None of the four cases is new. Reason-maintenance systems (Doyle 1979; de Kleer 1986) find every conclusion that
rested on a retracted premise, provided each conclusion recorded its premises when it was drawn. Fu and Schneider's
keystone framework asks case 2 of scientific papers, by hand, after the fact. The nearest working design is in
software: a VEX statement, in which the publisher of a downstream product says, of an upstream vulnerability,
`affected`, `not_affected` (with a required justification), `fixed` or `under_investigation`.

The review in `LITERATURE.md` found no media or scholarly format in which the later publisher itself states such a
status about an earlier withdrawal. That rests on a small, unsystematic search.

## Proposal: a status per withdrawal, stated by the later publisher

For each withdrawal the publisher knows of that touches the subject of a later work, the later work's statement
carries one entry:

| Status | Case | Meaning | Must also give |
|---|---|---|---|
| `repeats` | 1 | This file makes the withdrawn claim. | The claim id in this statement, which should itself be `withdrawn`. |
| `depends-on` | 2 | A claim here rests on the withdrawn one. | Which claim, and whether it has other support (`sole` or `one-of-several`). |
| `not-affected` | 3 | The subject appears; nothing here rests on the withdrawn claim. | A reason a reader can check, e.g. "names the place; makes no claim about its earliest witness". |
| `addresses` | 4 | States the correction. This is today's `follows-withdrawal`. | The claim id here. |
| `under-review` | — | The publisher has not yet decided. | — |

Two rules carry the weight. A `not-affected` entry without a reason is invalid, as in VEX. And absence of an entry
means "not examined", never "not affected".

A second, independent step would make case 2 a lookup instead of a judgement: let each claim list the claims it
rests on (`restsOn: [ids]`), recorded when the claim is written. Then a withdrawal marks its dependants
mechanically. Whether a publisher can record such links completely enough to be useful is unknown.

## The examples, put through it

The voyage film has 11 withdrawn claims, all of the form "the earliest text to name X is passage P". The later
film, *Last Autumn*, was searched for the first word of each place name in its 86 claims (a string match, by an AI
model; no person has judged these).

| Withdrawn in the voyage film | Later film | Status that would be stated |
|---|---|---|
| Kantharos: Peace 137 (is 145) | cites Peace 145; a second claim gives the meanings of the name | `addresses`; `not-affected` for the second |
| Sounion: Odyssey 3.275 (is 3.278) | cites 3.278–280; four other claims about the cape, fort and temple | `addresses`; `not-affected` for the four |
| Salamis: Iliad 2.555 (is 2.557) | three claims name Salamis (wrecks, the fleet, a panic) | `not-affected`: none concerns its earliest witness |
| Aegina: Herodotus 3.59 (is Iliad 2.562) | two claims name Aegina | `not-affected`, same reason |
| Zea, Kephisos, Lykabettos, Halimous, Aixone, Elaiousa | no claim names the place | no entry needed |
| Athena Skiras | matched only on the word "Athena", in claims about other things | no entry; shows what a string match is worth |

So in this small corpus: two `addresses` (already recorded), about nine `not-affected`, no `repeats`, no
`depends-on`. That is a weak test of the scheme. The withdrawn claims are citation errors on which little else
rests, the same publisher made both films, and the interesting case, a later argument that quietly depends on a
withdrawn claim, does not occur. A corpus in which it does occur is needed before anything can be said about
whether the statuses work.

## What would have to be shown

- Independent people, given a withdrawal and a later work, agree on the status at a useful rate.
- A `not-affected` reason can be checked by someone other than the publisher.
- Declared `restsOn` links match what a reader finds by asking "would this still stand if that were removed?".
- Stating a status changes what readers or later authors do. Trials of retraction alerts suggest that telling
  people is not enough.

## What not to do yet

Do not add these fields to `SPEC.md`. The format has two worked films and one music release, all from one
publisher. The next evidence should come from another publisher's material, or from a case in this publisher's own
work where an argument, not a citation, has to be withdrawn.
