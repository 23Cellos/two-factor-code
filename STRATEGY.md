# Strategy

## The chosen line

> 847 291. Take your time — your login timed out twenty minutes ago, you reset everything and got in without me. I'm just here to make you feel late too.

151 characters, 153 bytes in UTF-8 (measured with Python `len()` on the
string and on its UTF-8 encoding). One line, no trailing newline.

## Why it wins on the five criteria, in order

### 1. It is the code itself, arriving after the login died

The line opens with the digits, spoken by the code ("847 291"), names the
dead login directly ("your login timed out twenty minutes ago"), and names
the user giving up on it in the strongest form there is: "you reset
everything and got in without me." The code is not narrating a late text
from outside the scene; it is the late text, speaking in first person
("I'm just here to make you feel late too"), after the scene it was sent
for has already ended.

### 2. The punch is the final sentence, and the urgency is inverted

Verification codes are supposed to demand hurry ("expires in 10 minutes").
This code opens with the opposite instruction — "Take your time" — which
is the first beat of the joke: the urgency is gone because the login is
gone. The line then lands on a short final sentence, "I'm just here to
make you feel late too," where the lateness the code itself is guilty of
is handed back to the user. The setup is one subordinate clause
(login timed out, password reset, got in without me); the punch is a
complete sentence of its own, so the timing reads as a beat and a landing
rather than one long explanation with a simile trailing off it.

### 3. The revenge reversal is the angle no stock line reaches

The first idea anyone reaches for is an apology ("sorry I'm late, you
already left"). This line does not apologise. The code's motive is a
reversal: it knows it is useless, it knows the user got in another way,
and its only remaining purpose is to pass its own lateness on to the
user as a feeling. That spiteful, deadpan turn — a code with a grudge,
delivering its digits and its verdict in one breath — is a voice, not a
generic late-arrival notice.

### 4. Every character is spent

- "847 291" rather than a word like "code": six digits doing the work of
  identifying the speaker, split in the groups users actually read aloud.
- "twenty minutes ago" rather than "ages ago" or "just now": a concrete
  overstay past a ten-minute validity window, in two words fewer than
  spelling out the expiry rule.
- "reset everything and got in without me" compresses the whole arc —
  gave up, recovered the account, no longer needs the code — into one
  clause. The earlier 177-character draft spent a second clause
  ("moved on — and I'm still here, lighting up your phone like a code
  with abandonment issues") saying the same arc again with a metaphor
  attached; the metaphor was cut and the clause was halved.
- No restated "sorry", no explanation of why codes are late, no trailing
  apology after the punch.

### 5. It stings anyone who has waited on a code

Everyone knows the sequence this line compresses: request the code, wait,
stare at a dead login, give up, reset the password, get in — and then the
original code buzzes in, minutes too late, demanding attention for a
problem that no longer exists. The sting is doubled by the ending: the
useless code does not just embarrass itself, it makes the user feel, for
one second, like the late one. That is the exact feeling of a buzzing
phone interrupting a login already won by other means.

## Revision history

The first implemented version (177 characters) ended "…and moved on —
and I'm still here, lighting up your phone like a code with abandonment
issues." It was measured and run locally, then revised once: the
double-clause tail was cut, "ages ago" / "reset the password" were
tightened to "twenty minutes ago" / "reset everything and got in without
me," a short final sentence was separated out, and the closing motive
was changed from the abandonment metaphor to the feel-late reversal, so
the punch lands as its own sentence on the final words.

## Rejected candidates and why they lost

All counts below were measured with Python (`len()` for characters,
UTF-8 encoding length for bytes).

| Candidate | Chars | Bytes | Why it lost |
| --- | ---: | ---: | --- |
| 847 291 here. The login timed out, you rage-clicked 'resend' three times, and now I arrive like an ex texting 'u up?' after you finally moved on. | 145 | 145 | The ex texting again is recognisable and the resend detail stings, but the late-ex metaphor is the first analogy most entrants reach for, and the punch behaves like the setup's tail rather than landing as a reversal. Lost on originality and timing. |
| 847 291. I was only valid for ten minutes, but don't worry — I'll be sitting in your texts forever as evidence you once tried to log in. | 136 | 138 | A melancholy souvenir angle: the code as a permanent record of a failed login. True, but wistful rather than funny, and it explains the expiry instead of landing a punch on it. |
| 847 291, fashionably late to a login that died waiting. You made tea, changed your password, and moved on; I brought the code anyway. | 133 | 133 | The domestic detail (made tea) is specific and the surrender ending is deadpan, but "fashionably late" is a stock phrase and three parallel beats spend the economy the ending needs. |
| You asked for me three resends, two timeouts, and one existential crisis ago. 847 291. Knock knock — nobody's login is home. | 124 | 126 | The knock-knock structure is a borrowed joke form, and the code's own identity is withheld until the middle of the line, weakening the code's-own-voice test that comes first. |
| 847 291. Don't rush — your login expired twenty minutes ago, you already reset everything, and I'm just here so you can feel late too. | 134 | 136 | The ancestor of the chosen line. It lost to it on timing only: the reversal is buried at the end of one long clause, where the chosen line separates it into a final sentence that lands on its own beat. |
| 847 291. I finally survived the carrier, the spam filter and your login timing out — tell me again how I only had ten minutes to live. | 134 | 136 | Self-pity about delivery delays: true to the experience, but the grievance is with the carrier, not with the dead login, so the scene drifts off the login that timed out. |
| 847 291. Your login is dead, your patience died first, and I arrived just in time to be useless. | 96 | 96 | The shortest candidate and the cleanest triple beat, but "just in time to be useless" states the joke's conclusion instead of turning it: there is no motive, no reversal, and nothing a stock line would not say. |
| 847 291. I know, I know — you timed out, swore off this site, and built a whole life without logging in. I'm only here to interrupt it. | 135 | 137 | "Interrupt it" is a weak final clause compared with the recorded arc (reset, got in), and the doubled "I know, I know" spends four words on a throat-clearing beat. |
| I'm 847 291, arriving just after you gave up, reset everything, and learned to live without that login. Please pretend I matter. | 128 | 128 | The pleading ending is sweet but passive: the code begs, where the chosen line's code retaliates. A judge weighing a beat that lands prefers the reversal. |

## Polish round: variants tried against the current line

The current line was kept after measuring four tightened variants
against it (characters / UTF-8 bytes). Scores below are S = strong,
A = adequate, W = weak against the five criteria in order —
(1) code's own late message, (2) punch lands on the final words,
(3) original angle, (4) economy, (5) sting. The current line scores
S on all five; none of the variants clearly beats it.

1. **No-rush variant** (145 chars, 147 bytes) — 1:S, 2:A, 3:S, 4:S, 5:S.
   > 847 291. No rush — your login expired twenty minutes ago, you reset everything and got in without me, so I'm only here to make you feel late too.

   Shorter than the chosen line, but "expired" names the session rather
   than the login timing out, and joining the reversal to the setup
   with ", so" makes the punch a consequence instead of a separate beat.

2. **Abandonment variant** (159 chars, 161 bytes) — 1:S, 2:A, 3:A, 4:W, 5:S.
   > 847 291. Your login timed out, you reset everything and got in without me — and I'm still lighting up your phone, because apparently I have abandonment issues.

   The clinging-ex image is funny, but the speaker is the code, so
   "like a code with abandonment issues" describes itself, and the
   eight extra words over the chosen line buy a metaphor the reversal
   does not need.

3. **Shorter reversal** (150 chars, 152 bytes) — 1:S, 2:S, 3:S, 4:S, 5:A.
   > 847 291. Take your time — your login timed out twenty minutes ago, you reset everything and got in without me. I'm just here so you can feel late too.

   One character shorter than the chosen line, but "so you can feel
   late too" states the code's hope where "to make you feel late too"
   states its act: the chosen wording gives the code more agency and
   more spite, which is where the sting lives.

4. **Moved-on variant** (156 chars, 156 bytes) — 1:S, 2:S, 3:A, 4:A, 5:A.
   > 847 291. Take your time. Your login timed out twenty minutes ago, you reset everything, got in without me, and moved on. I just wanted you to feel late too.

   Adding "Take your time." as its own fragment and restoring "moved
   on" spends twenty characters re-saying the arc the chosen line
   already compresses into "reset everything and got in without me."

The chosen line is the one candidate that keeps the concrete digits,
the timed-out login, the completed password reset, and a punch that
lands as its own final sentence — with the code's only remaining power
being the one the user feels.
