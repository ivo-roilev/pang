# Phase 6 Manual Playtesting Guide

## Overview
This guide provides systematic playtesting procedures to validate Phase 6 "Polish & Juice" implementation. All features should work together to enhance game feel and provide satisfying visual feedback.

## Prerequisites
- Game runs successfully with all 172 unit tests passing
- No syntax or compilation errors
- Pygame window opens without issues

## Test Environment Setup
1. Launch the game: `python src/main.py`
2. Play through multiple levels (at least 3)
3. Test each feature in the contexts listed below

---

## Feature 1: Ball Color Gradient

### Purpose
Balls display different red shades based on size level for instant visual threat assessment.

### Test Procedure

**Scenario 1.1: Size 1 (Smallest) - Light Pink**
- [ ] Launch game, view first ball
- [ ] Verify smallest balls (5px radius) appear as light pink
- [ ] Compare to other ball sizes to see gradient

**Scenario 1.2: Color Intensifies with Size**
- [ ] Observe ball colors as you progress through levels
- [ ] Verify progression: light pink → salmon → bright red → deep red → dark crimson
- [ ] Confirm each distinct size level has noticeably different shade

**Scenario 1.3: Immediate Threat Recognition**
- [ ] Without looking at ball radius directly, use color alone to assess threat
- [ ] Darker = more dangerous (larger), lighter = less dangerous (smaller)
- [ ] Verify this mental model works intuitively after a few seconds of play

**Acceptance Criteria**
- [ ] All 5 size levels display distinct red shades
- [ ] Colors are readable against black background
- [ ] Color progresses darker as size increases
- [ ] No color confusion or illegibility

---

## Feature 2: Ball Pop Particles

### Purpose
Visual feedback when balls are destroyed - satisfying burst effect with color-matched particles.

### Test Procedure

**Scenario 2.1: Pop Effect on Rope Hit**
- [ ] Shoot a rope at a small ball (size 1 or 2)
- [ ] Observe particles burst outward from ball center
- [ ] Verify ~10 particles spawn and fade over 0.4 seconds

**Scenario 2.2: Particle Color Matches Ball**
- [ ] Shoot different sized balls
- [ ] Observe particle colors match the destroyed ball's color
- [ ] Light pink particles from small balls, dark red from large balls

**Scenario 2.3: Particle Physics**
- [ ] Particles fly outward in all directions (not just up/down)
- [ ] Particles arc downward due to gravity (don't float indefinitely)
- [ ] Particles shrink as they age (fade to invisibility)

**Scenario 2.4: Visual Satisfaction**
- [ ] Popping a ball should feel "good" - satisfying visual response
- [ ] Particle burst should feel like appropriate reward for hitting ball
- [ ] Multiple pops in succession should not feel overwhelming

**Acceptance Criteria**
- [ ] Particles appear at correct ball position
- [ ] Particle count and duration are consistent
- [ ] Colors match destroyed ball's size-based color
- [ ] Physics (speed, gravity, fade) feel natural
- [ ] No performance issues (game doesn't stutter with many particles)

---

## Feature 3: Camera Shake on Player Death

### Purpose
Screen shake when player dies - adds impact and makes game-over moment more dramatic.

### Test Procedure

**Scenario 3.1: Shake Triggered on Collision**
- [ ] Let a ball hit the player (cause game over)
- [ ] Screen should shake briefly (approximately 0.3 seconds)
- [ ] Shake should be noticeable but not disorienting

**Scenario 3.2: Shake Intensity**
- [ ] Shake displacement should be moderate (~6px max)
- [ ] Not so intense it makes game unplayable
- [ ] Not so subtle it's unnoticeable

**Scenario 3.3: Shake Decay**
- [ ] Shake should gradually settle (not abruptly stop)
- [ ] Intensity should decay smoothly over duration
- [ ] Final shake frame should have zero offset

**Scenario 3.4: Game Over Text Stability**
- [ ] "GAME OVER" text should remain stable (not shake)
- [ ] Text should be readable despite shake effect
- [ ] Only game objects (field, balls, player) shake, not UI

**Acceptance Criteria**
- [ ] Shake activates on player collision
- [ ] Duration is approximately 0.3 seconds
- [ ] Intensity is noticeable but not jarring
- [ ] Shake decays smoothly
- [ ] Text overlays remain stable during shake

---

## Feature 4: Victory Confetti

### Purpose
Celebratory particle effects when level completes - makes victory feel rewarding.

### Test Procedure

**Scenario 4.1: Confetti Spawning**
- [ ] Complete a level (destroy all balls)
- [ ] Observe confetti particles spawn from top of screen
- [ ] Confetti should appear continuously during level complete pause

**Scenario 4.2: Confetti Visual**
- [ ] Particles should display bright colors (gold, yellow, lime green)
- [ ] Particles should drift downward with slight wobble
- [ ] Mix of colors creates festive, celebratory atmosphere

**Scenario 4.3: Confetti Duration**
- [ ] Confetti should continue for about 1-2 seconds
- [ ] Should not linger too long (would delay next level start)
- [ ] Should disappear when transitioning to next level

**Scenario 4.4: Victory Feel**
- [ ] Level completion should feel rewarding and satisfying
- [ ] Confetti should reinforce sense of accomplishment
- [ ] Visual should feel celebratory, not generic

**Acceptance Criteria**
- [ ] Confetti particles spawn during level complete pause
- [ ] Colors are vibrant and varied
- [ ] Particles drift downward with gravity
- [ ] Appropriate duration (1-2 seconds)
- [ ] Celebratory feel is achieved

---

## Feature 5: Countdown Message Skip

### Purpose
Player can press space to advance through countdown delays without waiting - improves pacing and respects player time.

### Test Procedure

**Scenario 5.1: Welcome Screen Skip**
- [ ] Launch game, see welcome intro messages
- [ ] Press space to skip to next message
- [ ] Each space press advances exactly one message
- [ ] Can skip all welcome messages by pressing space repeatedly

**Scenario 5.2: Level Countdown Skip**
- [ ] After completing a level, observe countdown (Ready! 5.4.3.2.1.Go!)
- [ ] Press space to skip messages
- [ ] Can skip through entire countdown quickly if desired

**Scenario 5.3: Level Complete Pause Skip**
- [ ] During level complete celebration (confetti + pause)
- [ ] Press space to skip celebration pause
- [ ] Advances to next level countdown

**Scenario 5.4: One Message Per Press**
- [ ] Press space once = advance one message
- [ ] Press space three times quickly = skip three messages
- [ ] No "super-skip" that jumps multiple messages per press

**Scenario 5.5: Timer Reset**
- [ ] After skipping a message, timer resets for new message
- [ ] New message displays for ~1 second before auto-advancing
- [ ] Messages don't disappear immediately after skip

**Scenario 5.6: No Backward Movement**
- [ ] Can't go back to previous messages with any action
- [ ] Skips are strictly one-way forward only
- [ ] Game doesn't regress to old messages

**Acceptance Criteria**
- [ ] Space key advances countdown messages
- [ ] Each press advances exactly one message
- [ ] Skip works in all three countdown states (welcome, level, complete)
- [ ] Messages don't flash or show wrong message briefly
- [ ] Timer resets properly after skip
- [ ] No regression to previous messages
- [ ] Game feels responsive to space input

---

## Integration Tests

### Test 5.1: Flow Through Complete Game Cycle
- [ ] Launch game
- [ ] Skip welcome messages (space key)
- [ ] Skip level countdown (space key)
- [ ] Play level with ball color gradient visible
- [ ] Destroy balls and observe pop particles
- [ ] Let ball hit player to trigger camera shake
- [ ] Complete next level and observe confetti
- [ ] Skip level complete pause (space key)
- [ ] Verify smooth transitions between all states

### Test 5.2: Visual Effects Coexistence
- [ ] Multiple visual effects should work together
- [ ] Particles + camera shake + colors + confetti all active
- [ ] No conflicts or visual glitches when multiple effects trigger
- [ ] Framerate remains stable with all effects active

### Test 5.3: Repeated Playthroughs
- [ ] Play 3-5 complete games in succession
- [ ] Verify all features work consistently
- [ ] No degradation or bugs after repeated use
- [ ] Memory usage remains reasonable (no leaks)

---

## Performance Validation

### Test 6.1: Frame Rate Stability
- [ ] Note frame rate with no effects active
- [ ] Note frame rate with many particles on screen
- [ ] Note frame rate during camera shake
- [ ] Note frame rate during confetti celebration
- [ ] All scenarios should maintain ~60 FPS

### Test 6.2: Particle Cap Enforcement
- [ ] Intentionally trigger many ball pops in quick succession
- [ ] Game should cap particles at 200 total
- [ ] Should not crash or stutter
- [ ] Oldest particles should fade as new ones spawn

### Test 6.3: Input Responsiveness
- [ ] Skip input (space key) should feel responsive
- [ ] No lag between space press and message advance
- [ ] Multiple rapid presses should be honored (no input loss)

---

## Playtesting Checklist

**Visual Polish**
- [ ] Ball colors are distinct and readable
- [ ] Pop particles look satisfying and disappear cleanly
- [ ] Camera shake is noticeable but not annoying
- [ ] Confetti feels celebratory and appropriate

**Interactivity**
- [ ] Skip feature (space key) is intuitive
- [ ] Skip works consistently in all countdown states
- [ ] No input lag or missed key presses
- [ ] Messages don't regress or flicker

**Game Feel**
- [ ] Overall experience feels more polished
- [ ] Visual feedback is satisfying
- [ ] Pacing improvements from skip feature are appreciated
- [ ] No jarring transitions or unexpected behavior

**Technical**
- [ ] 172/172 unit tests pass
- [ ] No error messages or crashes
- [ ] Frame rate remains stable (~60 FPS)
- [ ] No memory leaks or performance degradation

---

## Known Limitations / Not in Scope

- Particle trails or motion blur (Phase 7+ consideration)
- Sound effects (Phase 7)
- Animated sprites (Phase 7+)
- Multiple lives system (Phase 7)
- Scoring display (Phase 7)
- High score persistence (Phase 7)

---

## Playtesting Feedback Notes

Record observations here:

### What Worked Well
- [ ] Feature 1: Ball color gradient
- [ ] Feature 2: Pop particles
- [ ] Feature 3: Camera shake
- [ ] Feature 4: Confetti
- [ ] Feature 5: Skip feature
- [ ] Overall visual polish

### What Could Be Improved
- [ ] (Note any issues or suggestions)

### Bugs Found
- [ ] (List any bugs discovered during testing)

### Suggestions for Future Phases
- [ ] (Ideas for Phase 7 or beyond)

---

## Test Completion

- [ ] All scenarios passed
- [ ] All critical features validated
- [ ] No blocking issues discovered
- [ ] Feature ready for Phase 7 transition

**Playtest Date:** _____________  
**Tester:** _____________  
**Result:** ☐ Pass / ☐ Pass with Notes / ☐ Fail
