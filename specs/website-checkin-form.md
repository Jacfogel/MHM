# Website check-in form

> **File**: `specs/website-checkin-form.md`  
> **Purpose**: Full-page check-in selection, submission, and draft recovery  
> **Last Updated**: 2026-12-01  
> **Implementation**: `website/checkin.html`, `website/checkin.js`, `core/web_checkins.py`, `communication/message_processing/flows/checkin_flow.py`  
> **Automated tests**: `website/checkin.test.mjs`, `tests/unit/test_web_checkins.py`

## 1. Requirements

### 1.1. Requirement: Questions appear together

- GIVEN an enabled user has an open check-in
- WHEN they open the website check-in page
- THEN all remaining questions in the selected check-in SHALL appear together
- AND any earlier channel answers SHALL be preserved
- AND visual scale and yes/no selections SHALL remain editable until Save check-in
- AND activating an already selected card SHALL deselect it and update progress
- AND questions SHALL NOT display a separate Clear / skip button
- AND blank answers SHALL be skipped, with confirmation if every displayed answer is blank
- AND sleep periods SHALL require explicit addition instead of saving default times silently

### 1.2. Requirement: Submit through shared validation and completion

- GIVEN a signed-in user submits the form
- WHEN any answer is invalid or the form revision has changed
- THEN the form SHALL be rejected before applying any submitted answers
- AND the browser SHALL preserve drafts and show recovery guidance
- WHEN the form is valid
- THEN shared answer validation and check-in completion SHALL save it
- AND written answers SHALL never be interpreted as commands
- AND website submissions SHALL be serialized to prevent duplicate form saves
- AND disabled accounts/features SHALL not submit through the form endpoint
- AND the public Worker SHALL proxy GET and POST for `/api/checkins/form`, preserving authentication and origin checks

### 1.3. Requirement: Preserve uncertain-save recovery

- GIVEN completion cannot confirm storage
- THEN the browser SHALL keep its drafts and SHALL NOT report success
- AND a reload SHALL recover the current shared flow state

## 2. Manual test checklist

- Check desktop and phone layouts with scale, yes/no, sleep, and written questions.
- Use keyboard navigation to select, revise, clear, and submit answers.
- Check that completion appears once in Insights and messaging resumes normally.
- Change the check-in through another channel and verify stale form rejection.
- Disconnect the network during submission and verify visible draft recovery.

## 3. Related documentation

- [WEBSITE_GUIDE.md](../website/WEBSITE_GUIDE.md)
- [discord-checkin-flow.md](discord-checkin-flow.md)
