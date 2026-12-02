---
name: react-nextjs
description: Use for React and Next.js applications, App Router, server/client components, routing, data fetching, forms, caching, rendering and production optimization.
---
# React and Next.js engineering
1. Inspect package manager, React/Next versions, router mode, scripts, lint/test setup and deployment target; consult current official docs for version-sensitive APIs.
2. Map routes, layouts, loading/error/not-found boundaries, server/client responsibilities and data ownership.
3. Prefer Server Components by default in App Router; add Client Components only for interactivity, browser APIs or client state.
4. Keep secrets and privileged data server-side. Validate inputs on the server and enforce authorization at every data boundary.
5. Choose data fetching, caching, revalidation and mutations deliberately; avoid stale or cross-user cached data.
6. Use semantic HTML, accessible forms, keyboard navigation and complete loading/empty/error/success states.
7. Optimize images, fonts, bundles, streaming and hydration; avoid unnecessary client JavaScript and layout shifts.
8. Test route behavior, auth boundaries, forms, responsive layouts and production build.
## Deliver
Route map, component boundaries, data flow, cache strategy, API/schema changes, test plan and deployment notes.
## Quality gate
No secret leakage, accidental client-side privilege, stale private cache, hydration warnings or unverified build claims.
