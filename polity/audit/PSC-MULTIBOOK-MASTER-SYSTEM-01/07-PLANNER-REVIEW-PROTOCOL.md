# 07. Planner review protocol

## 1. Review aim

The planner review should finish the design.

It should not restart the design from zero.

The planner receives one packet and one prompt.

The planner returns one ruling and one question list.

## 2. Review sequence

1. Read the decision request in File 00.
2. Read the persuasion and risk case in File 01.
3. Check the Polity board in File 02.
4. Check the factory and operating model in Files 03 and 04.
5. Check subject adapters in File 05.
6. Check templates in File 06.
7. Check immediate engagement limits in File 08.
8. Check scaling and risk gates in File 09.
9. Return the ruling in the format below.

## 3. Ruling format

| Field | Entry |
|---|---|
| Clause or file | Exact section |
| Decision | ACCEPT, MODIFY or REJECT |
| Replacement text | Required for MODIFY or REJECT |
| Reason | Risk controlled by the change |
| Files affected | Exact planner or production files |
| Question id | Link where an answer is still needed |

## 4. Question rule

Use ids `Q-PL-01` onward.

Ask one question per row.

Name the decision blocked by the question.

Name who can answer it.

Name the source needed.

Do not scatter questions through prose comments.

## 5. One copy ready prompt for the planner

```text
Repository: sindhusinha10-cmyk/mp.
Planner branch: arena/edcf8c4f-mp.
Auditor branch: arena/861081c9-mp.
Implementor branch: arena/fee670f7-mp.
Auditor packet commit: named in the transmittal.
Read polity/audit/PSC-MULTIBOOK-MASTER-SYSTEM-01/ in full.
Also read File 14 in polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/.

Review the proposal as the planner.
Do not rewrite production files.
Return one ruling file on arena/edcf8c4f-mp.
Proposed path: polity/blueprints/RULINGS-PSC-MULTIBOOK-MASTER-SYSTEM-01.md.

Mark every major clause ACCEPT, MODIFY or REJECT.
Give replacement text for every MODIFY or REJECT entry.
State the risk controlled by every change.
Approve or amend the Polity chapter board in File 02.
Approve or amend the factory stages in File 03.
Approve or amend work limits in File 04.
Approve or amend subject adapters in File 05.
Approve or amend schemas and checker duties in File 06.
Approve or amend immediate implementor engagement in File 08.
Approve or amend scaling order in File 09.

Put every question in one table.
Use Q-PL-01 onward.
For each question name the blocked decision.
Name the person or role who can answer.
Name the source needed.

Name the exact planner files approved for transfer to fee.
Name the first active checkpoint after your ruling.
Return one planner commit hash and one exact file list.
```

## 6. After the ruling

The auditor consolidates planner modifications.

Architecture AI expands only the approved system.

The implementor receives one active master prompt.

No later wave prompt is issued for ordinary checkpoint work.
