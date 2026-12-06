# AGENTS.md — BiteWise Project Conventions & Engineering Rules

## 1. Product Identity & Core Honesty Rules
- **Product Name:** BiteWise ("Search once. Compare everything available. Find the best deal. Order comfortably.")
- **Strict Honesty:**
  - Never scrape third-party platforms or bypass anti-bot protections.
  - Never invent official partner API endpoints, checkout URLs, or live prices.
  - Always label simulated prices clearly as **Simulated Demo** when partner credentials are absent.
  - Never coerce missing/unknown fee values (`None`) to `0`. Display "Not disclosed" and downgrade price confidence to `partial`.
  - Never claim clicking "Order Now" places an order automatically or transfers a third-party cart.

## 2. Technology Stack
- **Backend:** Python, FastAPI, SQLAlchemy 2.0, Pydantic v2.
- **Frontend:** Server-rendered Jinja2 templates, HTML5, CSS3, Vanilla JS. No React/Next.js.
- **Database:** SQLite locally (`data/bitewise.db`), PostgreSQL/Supabase-compatible via `DATABASE_URL`.
- **Testing:** Pytest + FastAPI `TestClient`.

## 3. Coding Standards
- Keep business logic in services/providers, never in route handlers or templates.
- Exact variant matching: comparisons must use exact `food_variant_id`.
- All state-changing web routes must verify CSRF tokens; `/admin` routes must enforce `require_admin`.
- Passwords must use salted `hashlib.scrypt` and never be logged or serialized.
