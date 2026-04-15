# JobPulse Database Schema

*Note: This PostgreSQL database is hosted on **Supabase**.*

## 1. Entity Relationship Diagram 
```mermaid
erDiagram
    USERS ||--o{ SUBSCRIPTIONS : has
    COMPANIES ||--o{ SUBSCRIPTIONS : tracked_by
    COMPANIES ||--o{ JOBS : posts
    USERS {
        uuid id PK
        string email
        string password "Hashed"
        string preferences
        boolean is_active
        boolean is_verified
        timestamp created_at
    }
    COMPANIES {
        uuid id PK
        string name
        string career_page_url
        string scraper_type
        int scrape_interval_minutes
        timestamp last_scraped_at
        boolean is_active
    }
    JOBS {
        uuid id PK
        uuid company_id FK
        string title
        string location
        string link "UNIQUE"
        string description_hash
        string status
        timestamp posted_at
        timestamp created_at
    }
    SUBSCRIPTIONS {
        uuid user_id FK, PK
        uuid company_id FK, PK
        timestamp created_at
    }
```
![ER Diagram](image.png)

## 2. Table Definitions & Types

**`users`**
*   `id`: UUID (Primary Key)
*   `email`: VARCHAR(255) (UNIQUE, INDEXED for fast login)
*   `password`: VARCHAR(255) *(Make sure to store a secure hash, never plain-text)*
*   `preferences`: JSONB / TEXT (For storing user-specific notification settings)
*   `is_active`: BOOLEAN (Default: true)
*   `is_verified`: BOOLEAN (Default: false. Used to confirm email before sending alerts)
*   `created_at`: TIMESTAMP

**`companies`**
*   `id`: UUID (Primary Key)
*   `name`: VARCHAR (UNIQUE)
*   `career_page_url`: VARCHAR
*   `scraper_type`: VARCHAR (e.g., 'colly_static', 'chromedp_dynamic' - helps the Go worker know how to scrape it)
*   `scrape_interval_minutes`: INT (Default 60. Adjust frequency based on company size)
*   `last_scraped_at`: TIMESTAMP (Updated by the Go scraper when it finishes)
*   `is_active`: BOOLEAN (If false, the Go scraper ignores this company)

**`jobs`**
*   `id`: UUID (Primary Key)
*   `company_id`: UUID (Foreign Key -> `companies.id`)
*   `title`: VARCHAR
*   `location`: VARCHAR (Nullable)
*   `link`: VARCHAR (UNIQUE Constraint) - **Crucial for scraping:** The Go scraper can use an UPSERT based on this link to efficiently save jobs without checking if they exist first.
*   `description_hash`: VARCHAR (Nullable. Used to monitor if the description changes)
*   `status`: VARCHAR (Default: 'open'. Switched to 'closed' when the job is no longer found)
*   `posted_at`: TIMESTAMP (The date the company states they posted it, if available)
*   `created_at`: TIMESTAMP (When our system discovered it, defaults to `NOW()`)

**`subscriptions`** (Junction Table)
*   `user_id`: UUID (Foreign Key)
*   `company_id`: UUID (Foreign Key)
*   *(Composite Primary Key on `user_id` and `company_id` to prevent duplicate subscriptions)*
