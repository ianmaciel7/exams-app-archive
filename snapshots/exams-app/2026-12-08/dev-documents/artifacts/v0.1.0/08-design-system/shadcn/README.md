# React + TypeScript + Vite + shadcn/ui

This is a template for a new Vite project with React, TypeScript, and shadcn/ui.

## Adding components

To add components to your app, run the following command:

```bash
npx shadcn@latest add button
```

This will place the ui components in the `src/components` directory.

## Using components

To use the components in your app, import them as follows:

```tsx
import { Button } from "@/components/ui/button"
```


## Official reference gallery

This project is **preview-only**, not the production application. The original source commit is `c666d3cf934de461faf5ebfb24717cf06ab3bbd5` (shadcn/ui, MIT; license in `src/official/LICENSE`). The manifest inventories 532 unique example sources: 531 documentation examples and the Sonner registry example. There are 535 distinct card/example combinations in 88 cards.

Imports are adapted to the existing Base Nova configuration and Exams tokens; official examples referencing other shadcn styles (e.g. Rhea), Next-specific helpers and RTL imports are adapted to the Vite preview context. The code is not an assertion of identical pixels across styles. AI examples use upstream synthetic chat fixtures; no production AI provider is configured. The Persian calendar uses the isolated v9 dependency alias because the existing v10 package does not expose that entry point.

- `npm ci`
- `npm run build:previews`
- `npm run verify:official` (Chrome; optionally set CHROME_PATH)
- Source inventory: `src/official/manifest.json`
- Render evidence: `official-smoke-results.json`

The verifier exercises initial rendering at 900px in light and dark for each selectable reference. All 535 cases passed with no horizontal document overflow at that viewport. This is not full visual, functional, touch, screen reader or RTL acceptance. The original app-specific specimens and unapproved visual identity remain intact.
