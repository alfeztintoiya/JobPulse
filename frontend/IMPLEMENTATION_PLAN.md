# JobPulse Frontend Implementation Plan

## 1. Tech Stack Overview
- **Framework:** Next.js (App Router) for solid performance, SEO, and fast page loads.
- **Styling:** Vanilla CSS following modern design aesthetics (Glassmorphism, smooth gradients, dark mode features) as per instructions.
- **State Management:** Zustand (for lightweight global state like user session) and React Query / SWR (for API data fetching and caching).
- **Icons:** React Icons or Lucide React.
- **Animations:** Framer Motion for micro-animations and smooth page transitions.

## 2. Directory Structure
```text
frontend/
├── src/
│   ├── app/                 # Next.js App Router (pages and layouts)
│   │   ├── (auth)/          # Login, Register pages
│   │   ├── dashboard/       # Main user dashboard
│   │   ├── layout.tsx       # Root layout, Navbar, Footer
│   │   └── page.tsx         # Landing Page
│   ├── components/          # Reusable UI components
│   │   ├── ui/              # Buttons, Inputs, Modals, Cards
│   │   ├── jobs/            # JobCard, JobList
│   │   └── companies/       # CompanySubscriptionList
│   ├── lib/                 # Utility functions, axios instances
│   ├── styles/              # Global CSS, variables, design tokens
│   └── store/               # Zustand state stores
├── package.json
└── next.config.mjs
```

## 3. UI/UX & Formatting Guidelines
- **Premium Aesthetics:** We will use a highly polished UI. Smooth subtle shadows, modern fonts (e.g., 'Inter', 'Outfit'), and visually appealing gradient accents.
- **Dynamic Interactions:** Cards will have hover effects, buttons will provide tactile feedback via transform scaling, and pages will fade in.
- **Responsive:** Fluid and responsive layout across mobile, tablet, and desktop viewports.

## 4. Key Screens & Features
### Landing Page
- Hero section explaining the value proposition.
- Call to action (Sign Up / Log In).
- Features overview.

### Authentication Pages
- Registration form with validation.
- Login form.

### User Dashboard
- **Sidebar/Top Nav:** Links to Jobs, Subscriptions, Profile.
- **Main Feed:** A reverse-chronological feed of the latest jobs from subscribed companies.
- **Manage Subscriptions:** A visual grid of available companies with toggle buttons to subscribe/unsubscribe.
- **Job Cards:** Clean cards displaying Job Title, Company Logo/Name, Location, Posted Timestamp, and an "Apply Now" external link.

## 5. State & Data Flow
1. **User Authentication:** Upon login, store JWT in HTTP-only cookies or memory, and set global user state.
2. **Data Fetching:** Use React Query to fetch `GET /api/jobs` and `GET /api/subscriptions`. This handles loading states, caching, and background refetching.
3. **Interactions:** When a user toggles a subscription, perform an optimistic UI update, then trigger the `POST / DELETE /api/subscriptions` endpoint to sync with the backend.

## 6. Phase-by-Phase Execution
- **Phase 1:** [IN PROGRESS] Initialize Next.js project and setup Global CSS variables & design tokens.
- **Phase 2:** Build reusable UI components (Buttons, Inputs, Cards).
- **Phase 3:** Implement Authentication pages and integrate with backend Auth endpoints.
- **Phase 4:** Build the Dashboard structure and Subscription management flow.
- **Phase 5:** Implement Job Feed, connect to backend API, and polish animations/responsiveness.
