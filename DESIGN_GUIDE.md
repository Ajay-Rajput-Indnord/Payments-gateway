# Refunds Admin — Design Guide

Internal admin SPA for support agents and finance approvers to raise, approve
and track refunds against card captures. Built with Next.js (App Router),
TypeScript, Tailwind CSS v4 and shadcn/ui.

## Stack

| Concern           | Choice                                                                                       |
| ----------------- | -------------------------------------------------------------------------------------------- |
| Framework         | Next.js 15 (App Router), React 19, TypeScript                                                |
| Styling           | Tailwind CSS v4, theme tokens in `src/app/globals.css`                                       |
| Component library | shadcn/ui (`src/components/ui`) — the only UI kit; extend it before adding anything else     |
| Icon library      | lucide-react — the only icon set; never emoji or hand-drawn SVG                              |
| Forms             | React Hook Form + Zod resolver (wired in per form, not yet used by this scaffold)            |
| Tests             | Vitest + React Testing Library (`npm test`), Playwright (`npm run e2e`)                      |
| Lint / format     | ESLint (`next/core-web-vitals`, `next/typescript`), Prettier + `prettier-plugin-tailwindcss` |

Add further shadcn/ui components with `npx shadcn@latest add <name>` — never
hand-write a component the library already provides.

## Design tokens

All colour, radius and font tokens live as CSS variables in
`src/app/globals.css`, consumed through Tailwind's `@theme inline` so classes
like `bg-primary`, `text-muted-foreground` or `rounded-lg` always resolve to a
token — never a raw hex value or arbitrary Tailwind value in component code.

- **Accent** — `primary` / `ring` / `sidebar-primary` are a single blue
  (`oklch(0.488 0.208 263.3)` light / lighter in dark mode), used for the one
  primary action per screen, links and focus rings.
- **Neutrals** — `background`, `foreground`, `card`, `muted`, `border` etc.
  follow shadcn's neutral scale for surfaces and text.
- **Status colours** — refund status is never shown by colour alone (always
  paired with its text label), but each status has a dedicated, named token
  pair (background + a foreground that keeps body text at 4.5:1+ contrast):

  | Status           | Token                                            |
  | ---------------- | ------------------------------------------------ |
  | Pending approval | `status-pending` / `status-pending-foreground`   |
  | Approved         | `status-approved` / `status-approved-foreground` |
  | Executed         | `status-executed` / `status-executed-foreground` |
  | Failed           | `status-failed` / `status-failed-foreground`     |
  | Rejected         | `status-rejected` / `status-rejected-foreground` |

  Use these for the status badge on later screens, e.g.
  `bg-status-executed text-status-executed-foreground`.

- **Radius** — a single scale (`radius-sm` … `radius-4xl`) derived from one
  `--radius` value; don't set one-off corner radii.

## App shell

`src/components/app-shell/app-shell.tsx` wraps every route:

- A header with the product name and a role switcher (see below). Full width,
  sticky, one height (`h-14`) throughout.
- A persistent left sidebar on `md:` and up (`src/components/app-shell/sidebar-nav.tsx`),
  replaced by a slide-out sheet (`src/components/ui/sheet.tsx`) behind a
  labelled "Menu" button below `md:`.
- Both sidebar and sheet render from the same nav config
  (`src/lib/nav.ts`) so desktop and mobile navigation can never drift apart.
- The active nav item is marked with `aria-current="page"` and an accent
  background — never colour alone, the current page is also announced to
  assistive tech.
- Main content is capped at `max-w-5xl` and padded responsively
  (`px-4` phone → `px-6`/`px-8` tablet/desktop); no screen should widen past
  that without a reason.

## Role-aware navigation

There is no auth system yet (not in scope for this task). Until one exists,
`src/lib/role.tsx` holds a **dev-only** "viewing as" role in React context +
`localStorage`, switched from the header's role dropdown
(`src/components/app-shell/role-switcher.tsx`), clearly labelled "Viewing as
(dev only)" so it is never mistaken for a finished account menu. Replace this
with a real session/identity lookup once auth is built — the nav config and
shell don't need to change, only where `role` comes from.

Nav visibility, from `src/lib/nav.ts`:

| Screen          | Route                             | Visible to                      |
| --------------- | --------------------------------- | ------------------------------- |
| Raise Refund    | `/raise-refund`                   | Support agent                   |
| Pending Refunds | `/pending-refunds`                | Finance approver                |
| Failed Refunds  | `/failed-refunds`                 | Finance approver                |
| Refund Detail   | `/refunds`, `/refunds/[refundId]` | Support agent, finance approver |

## Screen conventions

Every screen (placeholders included):

- Has one `<h1>` title and a one-line subtitle stating what the screen is for.
- Uses `EmptyState` (`src/components/empty-state.tsx`) for "nothing here yet"
  states — icon, title, one-sentence description, optional action — never
  bare text. The four screen routes currently render it to say their real
  content lands in a follow-up task; replace that call with the real
  loading/empty/error states as each screen is built.
- Is responsive by default: the shell's padding and the `sm:grid-cols-2`
  patterns on this page are the baseline; build each new screen mobile-first
  and check it at 375px before shipping.

## Words

Match the specification's vocabulary on screen, not internal field names:

- Refer to a capture's `refund-summary` as its **refundable balance**.
- Show refund status as **Pending approval**, **Approved**, **Executed**,
  **Failed** or **Rejected** — never a raw status code.
- Show the fixed reason codes as **customer_request**, **duplicate**,
  **fraud**, **goods_not_received**, **other**; `other` requires a note.
- Label the approve/reject free-text fields **note**, not "comment".
- Show a successful acquirer call as the **acquirer reference**; a declined
  one as the **decline reason**.
