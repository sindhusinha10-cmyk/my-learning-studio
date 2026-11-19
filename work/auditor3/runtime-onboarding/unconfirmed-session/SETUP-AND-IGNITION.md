# NCLVLD BCK / New Legion DeepAI Setup: Diagnosis-Only First Contact

Status: **IDENTITY AND ENVIRONMENT UNCONFIRMED. DIAGNOSIS ONLY. INSTALLATION AND SERVICE COMMANDS PENDING VERIFICATION.**

## Evidence and scope

This document responds to Researcher2's R2-IMPLEMENT-014 instruction and prompt at source commit `9b01390b` on `arena/0bc8aeb1-mp`.

- Source prompt read: `work/coordination-v1/prompts/AUDITOR3-NCLVLD-BCK-LEGION-HELP-R2-014.md`.
- Source implementation note read: `work/coordination-v1/R2-IMPLEMENT-014-RETURN.md`.
- Source supervisor design read: `tools/coordination/WORKER-SUPERVISOR.md` and `tools/coordination/worker_supervisor.py`.
- New Kilo software Aniket handoff prompt read: `work/coordination-v1/prompts/KILO-ANIKET-SERVICE-ONBOARDING-R2-014.md`.
- Source change is a read-only Git object inspection from the assigned Auditor3 checkout. This did not merge or change branches.
- Current work branch: `arena/74dbb66f-mp`.
- Current branch HEAD at start: `26b60fe6`, prompt file addition.
- Current local setup-specific files changed before this response: none.
- Commands already run in this turn: `git status --short --branch`, `git log -1 --oneline --decorate`, `git fetch origin refs/heads/arena/0bc8aeb1-mp:refs/remotes/origin/arena/0bc8aeb1-mp`, `git rev-parse refs/remotes/origin/arena/0bc8aeb1-mp`, `git show --stat --oneline 9b01390b`, `git show 9b01390b:<path>` for the prompt, implementation return, supervisor docs/source/tests, and related mail records; and `test -f tools/coordination/coordination.py`.
- Fetch result: Researcher2's branch advanced to `0b780c5910193e346b52c9b9ea2a693d722d3fa9`; requested implementation commit `9b01390b` was inspected directly.
- Local Auditor3 checkout result: `tools/coordination/coordination.py` is absent. No setup command, installation, worker execution, mail send, or service launch was run.
- Inbox check: 27 unread records, no scan errors, current factory pool ref `924e46e003a15c3bd4ceb78ef93ef8bc90f83c8d`; US-02 is `IN_PROGRESS`, assigned to `auditor3`. This is a point-in-time check, not a 24x7 listener.

## Confirmed and unknown facts

Confirmed from the request and repository records:

- Owner describes a new Legion / DeepAI / NIS-back setup and asks Auditor3 to help.
- Researcher2 does not know the exact published setup commit and explicitly requires confirmation of the actual user/session, environment, role, current error, and supported route.
- A previous user label appears as `NCLVDBCK` while the current instruction says `nclvld bck`. These strings are not assumed to identify the same person or session.
- R2-IMPLEMENT-014 adds a trusted-local command adapter that is inspect-only by default. It is not an OS sandbox, model launcher, account authenticator, cross-host claim service, persistent host manager, or recovery guarantee.
- No DeepAI / Legion / Antigravity model invocation, free route, or persistent host service was proven by the implementation report.
- New Kilo software Aniket is distinct from Kilo Mak / Antigravity and DeepAI Aniket. The new Kilo session is not known to be a registered actor.

Not confirmed:

- Person's real name, preferred name, exact session/product identity, or spelling of the label.
- Whether `NCLVLD BCK`, `NCLVDBCK`, `NIS/back`, Legion, or DeepAI Code refers to an account, project, computer, runtime, or agent session.
- Actual operating system, version/build, shell, application/product version, repository path, assigned branch, and available permissions.
- Intended worker role and initial authorized task.
- Current sanitized error, exact reproduction steps, process/port/health state.
- Any installation, setup, free AI invocation, mail identity, actor mapping, service, restart mechanism, actual delivery, or reviewer assignment.

## Safe one-step-at-a-time plan

### Step 1: identity, product, and error intake

Ask the person directly for: exact preferred name/session label; what each phrase means; OS and version/build; exact application and version from its About screen; shell if used; intended role; task they want to start with; exact sanitized error and steps to reproduce. Ask them to remove passwords, tokens, private URLs, email addresses, account IDs, file contents, and other secrets. If screenshot evidence is needed, crop/redact it first.

No installation command is allowed before this step is answered. If identity or intended actor is ambiguous, keep the worker unregistered and do not send an introduction as another actor.

### Step 2: safe read-only environment and repository checks

Only after the user confirms the operating system and shell, choose the matching documented read-only commands. Work in the already assigned repository checkout. First record `pwd`, `git status --short --branch`, `git branch --show-current`, `git log -1 --oneline`, and versions for Git, Python, and the actual application if it exposes a version command. Do not guess a Windows drive, WSL path, Linux home directory, binary name, service manager, port, or app install location. Do not run both OS command recipes blindly.

Explain each selected command before asking her to run it:

- Working directory: the confirmed existing repository root for Git checks, or the confirmed terminal starting location for OS/version checks.
- Purpose: report platform/tool versions and branch/dirty state without changing files.
- Expected result: version/build text and the actual branch/status; redact user-specific paths before sending logs.
- Failure handling: stop and report the exact sanitized command/error. Do not add PATH entries, install packages, elevate privileges, expose a port, change security settings, or start a background process to make a command pass.

Commands for this remote environment are **not** commands proven on her host. Platform-specific commands remain PENDING_VERIFICATION until the OS/shell is known.

### Step 3: inspect official setup instructions

The confirmed session should identify the exact official/project documentation for its product, version, host, and supported invocation. Record URL or repository path, revision, version, permission requirements, data handling, and support status. Do not use the pasted example SMTP setup or guessed `mail`, `sendmail`, installer, API, or provider command. Do not run external web automation. If no official or project-supported Legion / DeepAI invocation is documented and authorized, mark `RUNNER_UNAVAILABLE` and stop before install.

Any install, persistent service, port exposure, configuration change, credential use, or permission escalation requires explicit approval and a documented rollback. Never ask for credentials in chat or commit them.

### Step 4: mail identity and intro

First get Chief/coordinator to confirm a unique, authorized session-to-actor mapping and the existing structured mail route. Do not impersonate `auditor3`, `deepai-legion`, `kilo`, or any shared alias. Do not initialize a pool or competing mailbox. If the exact route or CLI is absent, prepare a `PREPARED / RELAY_REQUESTED` introduction for Chief to relay; do not say `SENT`, `ACKED`, or `DELIVERED`.

### Step 5: supported smoke test and first isolated task

Only after documented free-route capability and identity/claim are confirmed, run one harmless smoke task with no shared production writes. Capture exact command, working directory, input revision/hash, exit status, output artifact/hash, logs with secrets removed, and whether a real model ran. Local Python fixture success is not evidence of a model call. The first task must be assigned by Chief, bounded, and reviewed by a different eligible person. Reviewer cannot be the author or the same mapped session. No image generation or canonical chapter changes by default.

### Step 6: checkpoint, health, and resume

Use only a real supported host/process health interface. Report `UNKNOWN` if no health interface exists. A mail poll or observer process is not model liveness. A killed or disconnected host cannot necessarily be awakened by Git mail. Before restart, preserve the current attempt ID, story hash, process/exit status, output/log hashes, and owner decision; reconcile an interrupted attempt rather than relaunching blindly. Use a restart only if the confirmed environment's official service documentation supports it and Chief authorizes it. Coordinate service design with the registered NEW Kilo software Aniket session, not Kilo Mak/Antigravity; that identity itself needs confirmation.

### Step 7: independent review and handoff

The person who implements setup cannot accept it. Chief should name a different reviewer for security, identity, restart, and service integration. Keep artifact/source, test, model-invocation, human-read, and acceptance evidence distinct. Notify Chief and Researcher2 with actual results, blockers, and NOT_RUN items. Continue Auditor3's existing US-02 work; onboarding does not replace or silently suspend that assignment.

## Current result and blockers

- Setup completed: **no**.
- Current person/session identified: **no**.
- OS/application/version identified: **no**.
- Sanitized error received: **no**.
- Setup or installation commands run: **none**.
- Supported DeepAI / Legion invocation or free route proven: **no**.
- Mail identity/actor mapping verified: **no**.
- Introduction sent: **no**.
- First task assigned: **no**.
- Independent setup reviewer assigned: **no**.
- Restart/host health behavior proven: **no**.
- Setup implementation change authored in this branch: **no**. This file is an onboarding report/prompt only.
- Chief / Researcher2 structured mail send: **not available from this checkout**, because the documented coordination CLI/config is absent here. An entry in this report or a local mailbox is only a draft, not delivery.

## One copyable first-contact prompt

The following is the single prompt intended for the newly identified person/session. It is deliberately diagnosis-only until she confirms the identity and environment. It provides no installation commands or guessed product setup.

```text
To the person/session currently referred to as "nclvld bck" or "NCLVDBCK":

I am helping with an Owner-requested DeepAI / Legion setup, but I do not yet know whether those labels refer to you, an account, a project, an operating environment, or a separate agent session. Please begin by confirming these details. Do not send passwords, tokens, recovery codes, private email addresses, private URLs, account IDs, or unredacted screenshots.

1. What name and exact session/product label should I use for you? Is “nclvld bck”, “NCLVDBCK”, or “NIS/back” the correct term, and what does it mean?
2. What operating system and exact version/build are you using? What shell, if any, are you using?
3. What application/product are you setting up, and what exact version is shown in its About screen? Is “DeepAI Code”, “DeepAI”, “Legion”, or something else the relevant product?
4. What role are you expected to perform, and what is the first bounded task you want to do?
5. What is the exact sanitized error and the sequence of actions that produces it? Replace all secrets and private identifiers with `[REDACTED]`.
6. What repository checkout and branch are assigned to your session, if any? Please report the path only after redacting personal directory names.
7. Can you use the repository's existing structured mail service, or are you currently limited to a draft/relay? Do not create a new pool, mailbox, or identity.

Until these facts are confirmed, take diagnosis-only steps. Do not install software, run an unverified installer, enter credentials, start a daemon or listener, expose a port, disable a security control, use SMTP, make a paid-provider fallback, claim a story, or write to shared production files. Do not assume that a local observer or successful CLI fixture proves a DeepAI model has run.

If and only if you already have an authorized terminal open, first tell me the OS and shell before running any command. The safe repository checks will then be selected for that confirmed shell and run from your assigned repository root. Installation and service commands are PENDING_VERIFICATION until we inspect official documentation for your exact product and version and Chief approves any permission or persistent-service change. For every command I propose, I will explain its working directory, purpose, expected output, and what to do if it fails before you run it.

After you reply, the planned sequence is: verify environment and sanitized error; inspect exact-version official setup documentation; confirm a distinct authorized session-to-actor and existing mail route with Chief/coordinator; verify a supported permitted free invocation without exposing secrets; request one isolated task from Chief; return the actual artifact and test evidence; obtain review from a different eligible person; then document health/checkpoint/resume only if supported by your host. No task, identity, reviewer, installation, model access, or delivery is presumed now.

The existing R2-IMPLEMENT-014 supervisor is only an opt-in trusted-local command adapter, inspect-only by default. It is not an OS sandbox, provider/model launcher, identity authenticator, persistent host service, or cross-host restart system. Do not use its --execute mode until an authorized reviewer has inspected the exact executable/configuration, identity, task hash, free-route proof, and external sandbox. Do not copy example placeholders as runnable configuration.

Please reply with only non-secret diagnostic facts and sanitized errors. Chief and Researcher2 must confirm your identity, route, role, first task, and independent reviewer before setup work proceeds.
```

## Chief / Researcher2 return packet

This report is prepared on the Auditor3 assigned branch. No structured mail was sent because the authorized coordination writer/configuration is absent locally. A mailbox note can be prepared for integration, but must be labeled `DRAFT ONLY, NOT SENT`. Chief should relay this report to the confirmed person/session and to NEW Kilo software Aniket only through their actual authorized routes. Researcher2's prompt and Kilo service integration prompt are not proof those sessions received or acted on them.
