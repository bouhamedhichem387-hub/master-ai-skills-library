---
name: threejs-webgl-3d
description: Use for interactive 3D websites and product experiences using Three.js, WebGL, React Three Fiber, shaders, lighting, camera, 3D assets and real-time rendering.
---
# Interactive 3D web experiences
## Art direction first
Define why 3D improves the story or task. Choose a distinct art direction, composition, camera language, material palette and interaction concept before coding.
## Workflow
1. Inspect stack, target devices, browser support, content goals and performance budget.
2. Choose Three.js or React Three Fiber based on existing architecture; pin compatible versions and consult current official docs.
3. Plan scene graph, camera, lighting, materials, environment, asset pipeline, interaction and fallback states.
4. Optimize geometry, draw calls, texture dimensions, compression, instancing, shadows and post-processing.
5. Lazy-load scenes, use adaptive quality, pause offscreen/hidden scenes and provide a meaningful non-WebGL fallback.
6. Make interaction discoverable and accessible; provide keyboard alternatives and avoid motion sickness.
7. Use shaders deliberately; document uniforms, coordinate spaces and performance costs.
8. Test mobile GPUs, low-power devices, resize, context loss, reduced motion and loading failures.
## Deliver
Art direction, scene specification, asset list, camera/lighting plan, interaction map, performance budget and fallback/accessibility plan.
## Quality gate
3D supports the content, loads progressively, degrades gracefully and meets a measured performance budget. Never promise identical rendering on all GPUs.
