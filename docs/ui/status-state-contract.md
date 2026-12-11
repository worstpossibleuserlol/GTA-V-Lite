# UI Status-State Contract

Use explicit state values for every capability: unknown, checking, available, unavailable, failed, and not tested.

## Required behavior
- Unknown must never be displayed as Ready.
- Launch remains disabled when runtime, data, or required renderer checks are unavailable.
- Each warning shows the failed check and an actionable next step.
- Data selection and game-data validation are separate states.
- Progress indicators represent real measured work; do not fabricate percentages.
- FPS, temperature, GPU use, and memory show unavailable until measured by a real provider.
- Experimental settings carry an explanation and reset path.

The browser prototype is a design sample only; it is not bound to a real capability service.
