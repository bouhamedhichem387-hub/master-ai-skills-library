---
name: motion-interaction-design
description: Use when designing polished motion, transitions, micro-interactions, gestures, scroll effects, shared-element transitions, Android Compose animations or web animation systems.
---
# Motion and interaction design

## Principles
Motion communicates cause, hierarchy, continuity and feedback. It must not delay users, hide content or create visual noise. Respect reduced-motion preferences.

## Workflow
1. Identify the interaction purpose: orientation, state change, feedback, emphasis, spatial continuity or delight.
2. Define trigger, start/end states, duration, easing, distance, direction, interruption behavior and reduced-motion alternative.
3. Prefer short, coherent transitions; use spring physics for tactile gestures and restrained easing for interface transitions.
4. Stagger only when it clarifies sequence. Avoid animating large areas, layout-heavy properties or every element on scroll.
5. Ensure gestures have accessible alternatives and do not conflict with system navigation.
6. Web: use CSS transitions/keyframes for simple effects; use a motion library only when orchestration or layout transitions justify it. Animate transform/opacity where possible.
7. Android Compose: choose animate*AsState, AnimatedVisibility, AnimatedContent, updateTransition, Animatable or navigation/shared-element APIs according to state and lifecycle. Keep animation state stable and test interruption.
8. Provide reduced-motion behavior, pause/stop for nonessential long-running motion and no flashing patterns.

## Motion spec
For each key interaction document: purpose, trigger, from/to, duration range, easing/spring, properties, accessibility alternative and performance notes.

## Quality gate
Motion feels responsive, consistent and purposeful; remains smooth on modest devices; does not block tasks; works with keyboard/touch/accessibility and reduced motion.
