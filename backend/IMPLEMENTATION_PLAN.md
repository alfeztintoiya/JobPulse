# JobPulse System Architecture & Implementation Plan

## 1. Tech Stack Overview
- **Main API Backend:** Python 3.10+ with FastAPI (Asynchronous, high performance)
- **Cron & Scraping Service:** Go (Golang) for high-performance scheduling and web scraping
- **Database:** PostgreSQL (Shared between Python API and Go service)
- **Scraping Engine (Go):** Colly (for static HTML) and Chromedp / Go-Rod (for dynamic JS-rendered sites)
- **Queue/Broker (Optional):** Redis + Asynq (Go) if task queuing is needed, otherwise direct DB insertion via Cron schedule.
- **Authentication:** OAuth2 with JWT (handled by FastAPI)
- **Email Delivery:** SMTP package in Go, or `fastapi-mail` (SendGrid/Brevo)

## 2. Directory Structure
```text
project_root/
├── backend/             # Main Python FastAPI application
│   ├── app/
│   │   ├── api/         # API routes (FastAPI APIRouter)
│   │   ├── core/        # Config, security, logging
│   │   ├── crud/        # DB create, read, update, delete logic
│   │   ├── models/      # Database models
│   │   ├── schemas/     # Pydantic models for request/response
│   │   └── main.py      # FastAPI app entry point
│   ├── requirements.txt
│   └── .env
├── scraper-service/     # Go Microservice for Cron & Scraping
│   ├── cmd/
│   │   └── worker/      # Main entry point for the Go service
│   ├── internal/
│   │   ├── database/    # DB connection and queries
│   │   ├── scrapers/    # Site-specific scraper logic (Colly/Chromedp)
│   │   └── scheduler/   # Cron job registration
│   ├── go.mod
│   └── go.sum
└── frontend/            # Next.js Application
```

## 3. Database Schema (Shared)
- **User:** `id`, `email`, `password`, `preferences`, `is_active`, `is_verified`, `created_at`
- **Company:** `id`, `name`, `career_page_url`, `scraper_type`
- **Job:** `id`, `title`, `company_id` (FK), `location`, `link`, `description_hash`, `posted_at`, `created_at`
- **Subscription:** `id`, `user_id` (FK), `company_id` (FK)

## 4. REST API Endpoints (Python/FastAPI)
### Auth
- `POST /api/v1/auth/register`
- `POST /api/v1/auth/token` (Login)
- `GET /api/v1/users/me`

### Companies
- `GET /api/v1/companies`
- `POST /api/v1/companies` (Admin only)

### Subscriptions
- `GET /api/v1/subscriptions`
- `POST /api/v1/subscriptions`
- `DELETE /api/v1/subscriptions/{company_id}`

### Jobs
- `GET /api/v1/jobs` (Paginated, filterable)

## 5. Web Scraping & Background Jobs Workflow (Go)
1. **Scheduler:** Go service uses a cron scheduler (e.g., `robfig/cron`) to trigger scraping routines periodically.
2. **Company Fetching:** The Go worker queries the shared DB for active company scrape configurations.
3. **Scraper Engine:** 
   - Uses **Chromedp/Go-Rod** for SPAs (Single Page Applications) like Workday or Google careers.
   - Extracts job listings (Title, Link, Location, Date) concurrently using goroutines for extreme speed.
4. **Change Detection:** 
   - Generates a unique hash for each job listing (e.g., `md5(title + company_id + link)`).
   - Upserts into the `Job` table if the hash is new.
5. **Notification:** 
   - If new jobs are found, the Go service triggers a notification step.
   - It can either send formatting emails directly via standard Go templates, or post a webhook message to the Python API to trigger email dispatch.

## 6. Phase-by-Phase Execution
- **Phase 1:** [IN PROGRESS] Setup FastAPI project, Database connection, Auth (JWT), and basic endpoints.
- **Phase 2:** Initialize the Go microservice, handle DB connection, and setup the standard Go cron scheduler.
- **Phase 3:** Develop the first Scraper in Go and ensure data is correctly writing back to the shared database.
- **Phase 4:** Build the Next.js frontend to visualize the data exposed by Python API.
- **Phase 5:** Implement Notification subsystem (Email alerts on job discovery).
