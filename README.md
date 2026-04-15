# 🚀 JobPulse

JobPulse is a high-performance web scraping and job alert platform. It monitors company career pages and instantly alerts subscribed users when new jobs are posted.

## 🏗 System Architecture

The project is built on a modern, polyglot **Monorepo** architecture designed for extreme performance and scalability:

*   **Frontend (`/frontend`)**: Built with **Next.js (App Router)**. Uses Zustand for state, React Query for data fetching, and modern Vanilla CSS (glassmorphism, gradients) for a premium UI experience.
*   **Core API Backend (`/backend`)**: Built with **Python / FastAPI**. Handles all HTTP REST traffic, JWT Authentication, and exposes the database for the frontend to consume.
*   **Scraper Microservice (`/backend/scraper-service`)**: Built in **Go (Golang)**. Uses Go's concurrency model (Goroutines) and libraries like Colly/Chromedp to continuously scrape career pages on a tight Cron schedule.
*   **Database**: A **PostgreSQL** database hosted on **[Supabase](https://supabase.com/)**, shared seamlessly between the Python API and Go microservice.

## 📁 Repository Structure

```text
job-pulse-root/
├── backend/                  # Main Python API
│   ├── app/                  # FastAPI Application Routes & Models
│   ├── scraper-service/      # Go Worker Microservice (Cron/Scraping)
│   └── docs/                 # Backend documentation & schemas
├── frontend/                 # Next.js Application
│   ├── src/                  # React Components & Pages
│   └── docs/                 # Frontend documentation
└── README.md                 # Project Overview
```

## ⚙️ How it Works

1.   **Scraping**: The Go worker wakes up on a schedule, looks up active companies in Supabase, and scrapes their pages.
2.   **Collision Handling**: Using PostgreSQL `UNIQUE` constraints on Job URLs, the Go worker utilizes an ultra-fast `UPSERT` technique—preventing duplicates without expensive read-queries.
3.   **Consumption**: Users log in via the Next.js frontend, authenticate with FastAPI, and manage their company subscriptions to get tailored feeds.

## 🚀 Development Status

*   **Phase 1: `[IN PROGRESS]`** - Setup FastAPI project, Database connection, Auth (JWT), and basic endpoints.
*   **Phase 2:** Initialize the Go microservice, handle DB connection, and setup the standard Go cron scheduler.
*   **Phase 3:** Develop the first Scraper in Go and ensure data is correctly writing back to the shared database.
*   **Phase 4:** Build the Next.js frontend to visualize the data exposed by Python API.
*   **Phase 5:** Implement Notification subsystem (Email alerts on job discovery).
