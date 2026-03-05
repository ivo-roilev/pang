# Capability: Countdown Skip

**Purpose:** Allow player to advance through countdown sequences instantly by pressing space key, reducing wait time during level transitions and introductions

**Affected States:** `initial_welcome`, `level_countdown`, `level_complete_pause`

---

## ADDED Requirements

### Requirement: Space key advances countdown messages
During countdown transition sequences, the player SHALL be able to press the space key to advance to the next message instantly. Each space press SHALL advance exactly one message and reset the associated timer, giving that message a fresh 1-second window before auto-advancing. Skips are one-way only — pressing space cannot go back to previous messages.

#### Scenario: Space press advances one message
- **WHEN** the game is in `level_countdown` state showing message "Ready!" and player presses space
- **THEN** the game SHALL display the next message (e.g., "5") and reset the countdown timer

#### Scenario: Rapid space presses skip multiple messages
- **WHEN** the player presses space three times in rapid succession during `level_countdown`
- **THEN** the game SHALL advance three messages consecutively, one per press

#### Scenario: Cannot regress to previous message
- **WHEN** a space press advances the message index and the next frame calculates elapsed time from reset timer
- **THEN** the game SHALL use forward-only bounds checking to ensure the message index stays at or advances beyond the current position, never regressing to previous messages

### Requirement: Timer resets on space press
When the player presses space during a countdown state, the associated timer (`welcome_start_time`, `countdown_start_time`, or `level_complete_start_time`) SHALL be reset to the current time. This ensures the new message has a full 1-second window before auto-advancing.

#### Scenario: Message appears for full duration after skip
- **WHEN** space press changes message to "4" in countdown sequence
- **THEN** elapsed time from reset timer SHALL be ~0 seconds, and "4" SHALL display for approximately 1 second before auto-advancing to "3"

#### Scenario: Multiple spaces don't accelerate auto-advance
- **WHEN** player presses space twice to skip to third message, then neither presses space nor releases focus
- **THEN** the game SHALL wait the full 1-second interval before auto-advancing to the fourth message

### Requirement: Forward-only message index progression
Message index progression during countdown update SHALL only process calculated indices that represent forward motion. If frame-by-frame calculation would regress the index to a lower value, the progression SHALL not apply.

#### Scenario: Bounds checking prevents regression
- **WHEN** space press increments `current_message_index` from 1 to 2 and resets timer, then next frame calculates `int(elapsed_time)` = 0
- **THEN** the bounds check `if calculated_index > current_index` SHALL fail (0 > 2 is false), so index stays at 2

#### Scenario: Natural auto-advance applies bounds check
- **WHEN** message has displayed for 1 second, next frame elapsed time = 1.5 seconds, calculated index = 1 (higher than current=0)
- **THEN** bounds check passes (1 > 0 is true), index updates to 1 and message advances naturally

### Requirement: Space key input reused from shooting
The space key input for countdown message skip SHALL use the same `input_handler.is_shoot_pressed()` method that controls rope shooting during gameplay. No new key bindings or input handler modifications are required.

#### Scenario: Space press detected by input handler
- **WHEN** the game is in `level_countdown` state and `input_handler.is_shoot_pressed()` returns true (space key was pressed this frame)
- **THEN** the message index SHALL increment and timer SHALL reset without special input setup

### Requirement: Skip applies to all three countdown states
The space-key skip functionality SHALL be implemented in three countdown state update methods:
1. `update_initial_welcome()` — Skips through welcome intro messages
2. `update_countdown()` — Skips through "Ready?" and numeric countdown (5, 4, 3, 2, 1, "Go!")
3. `update_level_complete_pause()` — Skips through level complete celebration

#### Scenario: Welcome intro skip
- **WHEN** initial welcome state displays "Welcome!" and player presses space
- **THEN** message index advances, timer resets, and next message displays

#### Scenario: Level countdown skip
- **WHEN** level countdown state displays "Ready?" and player presses space
- **THEN** message index advances, timer resets, and numeric countdown (5) displays

#### Scenario: Level complete skip
- **WHEN** level complete state displays "You won Level X!" and player presses space
- **THEN** message index advances, timer resets, and celebration countdown (5, 4, 3, etc.) displays

---

## MODIFIED Requirements

### Requirement: Timer management in countdown transitions
Existing countdown behavior SHALL remain unmodified: messages auto-advance after 1 second of elapsed time. Space-key skip adds the timer reset mechanism to create a clean slate for each skipped message. The auto-advance functionality MUST work with or without space-key input.

#### Scenario: Auto-advance still works without space press
- **WHEN** player presses no keys during countdown
- **THEN** game SHALL auto-advance messages every 1 second as previously designed

---

## Acceptance Criteria

- [ ] Space key advances one countdown message per press (verified by manual testing)
- [ ] Each press resets timer; new message displays for ~1 second before auto-advance
- [ ] Multiple rapid presses skip multiple messages (e.g., 3 presses = skip 3 messages)
- [ ] Forward-only bounds check prevents backward movement on frame calculations
- [ ] All three countdown states (`initial_welcome`, `level_countdown`, `level_complete_pause`) support skip
- [ ] Space key uses existing `input_handler.is_shoot_pressed()` without new input setup
- [ ] Game compiles without errors
- [ ] All existing tests still pass with updated countdown logic
