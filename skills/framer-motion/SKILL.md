---
name: framer-motion
description: Use when implementing React interface animations with Framer Motion/Motion for React, including layout transitions, gestures, variants, scroll-linked effects and orchestration.
---
# Framer Motion / Motion for React
1. Inspect installed package and version; confirm current import/API from official docs.
2. Define motion purpose and state model before choosing animation primitives.
3. Use variants for coordinated sequences, layout animations for real spatial continuity and gestures only when discoverable.
4. Prefer transform and opacity; avoid animating expensive layout/paint properties without profiling.
5. Keep animation state in sync with React state; avoid duplicated sources of truth and hydration mismatches.
6. Respect prefers-reduced-motion and provide non-motion equivalents.
7. Ensure keyboard and touch alternatives, focus stability and no blocked interactions.
8. Test interruption, route changes, reduced motion, mobile performance and SSR.
## Deliver
Interaction spec, component/variant plan, timing/easing tokens and verification checklist.
