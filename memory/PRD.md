# PRD — Core Sure Business Services Website

## Original Problem Statement
Create a USA & Canada bookkeeping, accounting, accounts payable, accounts receivable services website with orange color combination. Pages: Home, About Us, Services, Pricing, Blog, Appointment. Social links (Facebook, LinkedIn etc). Pricing: hourly $9.99/hr bookkeeping, weekly 40hr $320, monthly FTE bookkeeping $1,499, monthly full-time dedicated AP staff $2,199. 1-week free trial. Company: Core Sure Business Services (coresure.us). Skydo payment link.

## User Choices
- Domain/email branding: coresure.us (user provided)
- Defaults used: simple appointment form → MongoDB, pre-written blog articles (static), placeholder Skydo URL (https://pay.skydo.com/coresure), placeholder social URLs, placeholder phone.

## Architecture
- Frontend: React 19 + Tailwind + shadcn, react-router (7 routes), Swiss-Brutalism orange (#FF5A00) theme, fonts: Cabinet Grotesk / Satoshi / JetBrains Mono
- Backend: FastAPI — POST/GET /api/appointments (uuid-based docs)
- DB: MongoDB `appointments` collection
- Blog: static data in /app/frontend/src/data/blogPosts.js (6 articles)

## Implemented (June 2026 — MVP)
- Home (hero, stats, services grid, why-us, blog teaser, CTA)
- About Us, Services (4 service sections), Pricing (4 tiers + FAQs + Skydo buttons + free-trial badge)
- Blog list + detail pages (6 articles)
- Appointment page: form → backend → MongoDB, success state
- Footer: Facebook/LinkedIn/Twitter/Instagram links, contact info, Skydo link
- Testing: iteration_1 — 100% backend & frontend pass

## Backlog
- P0: Replace placeholder Skydo URL, social URLs, phone number with real ones (need from user)
- P1: Email notification on new appointment (Resend/SendGrid); admin view of appointments
- P2: Testimonials section, blog admin panel, SEO meta tags/sitemap, live chat

## Test Credentials
None — no auth in this app.
