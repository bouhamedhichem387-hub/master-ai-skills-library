---
name: gsap-animation
description: Use for advanced timeline-based web animation, GSAP, ScrollTrigger, SVG animation, pinned scenes, sequencing and responsive motion storytelling.
---
# GSAP animation engineering
1. Confirm the animation has a communication purpose and does not obstruct navigation or reading.
2. Inspect framework lifecycle and installed GSAP/plugins; use only licensed/available plugins and current documented APIs.
3. Build scoped timelines; clean up/revert animations and ScrollTriggers on component unmount or route change.
4. Prefer transform/opacity; minimize layout thrashing and avoid excessive pinned sections.
5. Recalculate on responsive changes; avoid brittle hardcoded scroll distances.
6. Respect reduced motion, keyboard use and mobile touch behavior; provide a static narrative alternative.
7. Profile on mid-range mobile hardware and test resize, route navigation and content length changes.
## Deliver
Timeline map, trigger rules, breakpoints, reduced-motion fallback, cleanup plan and performance checks.
