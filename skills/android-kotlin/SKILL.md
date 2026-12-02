---
name: android-kotlin
description: Use when creating, designing, debugging or improving native Android apps in Android Studio using Kotlin, Jetpack Compose, Material 3, Navigation, Room, DataStore, coroutines or Android platform APIs.
---
# Android Studio and Kotlin engineering

## Workflow
1. Inspect Gradle files, Kotlin/AGP versions, min/target SDK, package structure, existing architecture and build variants.
2. Clarify app purpose, user journeys, offline needs, permissions, device range and distribution target.
3. Prefer Kotlin, Jetpack Compose and Material 3 for new native UI unless the project requires Views.
4. Separate UI, state, domain logic and data access. Use ViewModel and unidirectional data flow; choose repository boundaries deliberately.
5. Model UI as explicit loading, content, empty, error and offline states. Handle lifecycle-aware state collection.
6. Use coroutines/Flow for asynchronous work; Room for relational local data; DataStore for preferences; secure storage for sensitive tokens.
7. Request only necessary runtime permissions, explain why, handle denial and avoid background work without a valid use case.
8. Support adaptive layouts, system bars, edge-to-edge, dark theme, font scaling, TalkBack semantics and touch target sizing.
9. Add unit, UI and integration tests; inspect crashes, logs, build output and accessibility on representative screen sizes.

## Deliverables
Screen map, architecture, Compose components, state models, navigation, data layer, permission rationale, test plan and run/build steps.

## Quality gate
No main-thread network/database work, no leaked activity context, no exposed secrets, robust process recreation, clear error handling and verified Gradle/build status. Never claim an APK was built unless it was.
