# AI Automation

## Day 3 — `B14_ETL_Student_Data` (Student Data ETL Pipeline)

**Overview & Objective:** Downloads a raw student CSV from Google Drive, converts rows to JSON, normalizes email casing, cleans and validates fields via JavaScript, splits valid vs. invalid rows, removes internal error notes from valid records, exports both datasets as CSVs, and uploads them back to Google Drive.

### Workflow Flowchart

```mermaid
flowchart TD
    A["Manual Trigger (Click)"] --> B["Google Drive: Download student.csv"]
    B --> C["Extract from File (CSV to JSON)"]
    C --> D["Edit Fields: Lowercase & Trim Email"]
    D --> E["Split In Batches (Loop Over Items)"]
    E --> F["Code Node: Clean & Validate Fields"]
    F --> E
    E --> G["IF Node: Check reason Is Empty"]
    G -- "True (Valid)" --> H["Edit Fields: Remove 'reason' Field"]
    H --> I["Convert to File: students_clean.csv"]
    I --> J["Google Drive: Upload students_clean"]
    G -- "False (Invalid)" --> K["Convert to File: dropped_records.csv"]
    K --> L["Google Drive: Upload dropped_records"]
```

---

## Day 4 — Task 1: `B14_GoogleSheets_to_Gmail` (Sheets Summary Emailer)

**Overview & Objective:** Reads rows from the `students_clean` Google Sheet, prevents emails on empty or missing data, builds an HTML summary table with subject and body fields, and sends it via Gmail.

### Workflow Flowchart

```mermaid
flowchart TD
    A["Manual Trigger (Click Here)"] --> B["Google Sheets: Get row(s) in sheet"]
    B --> C["IF Node: Check Student_ID / row_number Not Empty"]
    C -- "True (Data Present)" --> D["Code Node: Build HTML Summary Table & Subject"]
    D --> E["Gmail: Send a message"]
    C -- "False / Empty" --> F["Stop / No Email Sent"]
```

---

## Day 4 — Task 2: `B14_Slack_Recipe_Bot` (Slack AI Recipe Assistant)

**Overview & Objective:** Listens to Slack channel messages, filters for user messages, extracts the dish name and channel ID, generates a concise bulleted list of ingredients with approximate quantities using an LLM chain, cleans formatting, and posts the reply to Slack.

### Workflow Flowchart

```mermaid
flowchart TD
    A["Slack Trigger (Enter Dish Name)"] --> B["IF Node (If-user Message): Check client_msg_id Exists"]
    B -- "True (User Message)" --> C["Set Node: Fetch the Dish and Channel"]
    C --> D["Basic LLM Chain (LLM - Generates Recipe)"]
    E["OpenAI Chat Model (gpt-4o-mini)"] -. "ai_languageModel" .-> D
    D --> F["Code Node: Clean the format"]
    F --> G["Slack Node: Send a message"]
```

---

## Day 5 — `headlines.py` (Top 5 News Headlines Scraper)

**Overview & Objective:** Fetches a news page (e.g., `https://www.bbc.com/news` ) using `requests` with a custom `User-Agent` header and timeout, checks the HTTP status code, parses headlines with `BeautifulSoup` , trims whitespace, skips empty or duplicate entries, handles fewer than 5 results safely, and prints numbered lines ( `1.` through `5.` or up to the available count).

### Execution Flowchart

```mermaid
flowchart TD
    A["Start headlines.py"] --> B["requests.get(URL, headers, timeout=10)"]
    B --> C{"HTTP Status OK (200)?"}
    C -- "No / Error" --> D["Raise / Print Status Error & Exit"]
    C -- "Yes" --> E["Parse HTML with BeautifulSoup"]
    E --> F["Select Candidate Headline Elements"]
    F --> G["Strip Text, Skip Empty & Deduplicate"]
    G --> H["Take Up to First 5 Headlines"]
    H --> I["Print Numbered Lines (1..N)"]
```
