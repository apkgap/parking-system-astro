# OK Parking Astro Frontend Rules (`frontend/AGENTS.md`)

## 1. Mandatory Custom `id` & Custom `class` on Every HTML Element
- **Every HTML element** in `.astro` layouts, pages, and React `.tsx` components (`header`, `nav`, `main`, `section`, `article`, `div`, `h1`–`h6`, `p`, `a`, `button`, `ul`, `li`, `img`, `span`, `footer`, form inputs) **MUST** have both:
  1. A unique **custom `id`** prefixed with `okp-` (e.g. `id="okp-home-hero-title"`). Inside `.map()` loops, append a unique ID or index (e.g. `id={`okp-vehicle-item-${vt.id}`}`).
  2. A semantic **custom BEM `class`** prefixed with `okp-` (e.g. `okp-home-hero__title`) placed **before** Tailwind utility classes.
- **`id` MUST always come before `class`**:
  ```html
  <section id="okp-home-hero" class="okp-home-hero py-12">
    <h1 id="okp-home-hero-title" class="okp-home-hero__title text-foreground">...</h1>
  </section>
  ```
- **Exception**: Purely decorative/icon `aria-hidden="true"` inline spans may omit `id` only if grouped inside a parent element that already has a clear `id` and `class`, though adding `id` + `class` to all structural/content elements is required.

## 2. Tailwind CSS v4 & Figma Design System (`src/styles/global.css`)
- Use **Tailwind CSS v4** utility classes and **shadcn/ui** components (`src/components/ui/`) everywhere; avoid `<style>` blocks and inline `style="..."` attributes.
- Always consume tokens mapped from Figma `15 · Design System` in `src/styles/global.css` (`bg-background`, `bg-card`, `text-foreground`, `text-muted-foreground`, `border-border`, `bg-primary`, `text-primary-foreground`, `text-[var(--primary-text)]`, `bg-accent`, `text-accent-foreground`) so both **Light** and **Dark** modes work automatically.

## 3. WordPress Data & Build Verification
- Fetch static page content and `okpPageMeta` via `wpGraphQL()` (`src/lib/graphql/client.ts` & `src/graphql/catalog.ts`) and dynamic booking/account data via the decoupled adapter (`src/lib/wp/api.ts`).
- Do **not** start `npm run dev` in the background if the user already has the dev server running; verify changes with `npm run build` in `frontend/`.
