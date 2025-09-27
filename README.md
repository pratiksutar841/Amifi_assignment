<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Amifi Assignment — README</title>
  <style>
    body { font-family: Inter, Avenir, Helvetica, Arial, sans-serif; line-height:1.6; margin: 24px; color:#111; background:#f7f8fb; }
    .container { max-width:900px; margin:0 auto; background:white; padding:28px; border-radius:10px; box-shadow:0 8px 30px rgba(20,30,60,0.08); }
    h1 { margin-top:0; color:#0f172a; }
    h2 { color:#0b1220; margin-bottom:8px; }
    pre { background:#0b1220; color:#e6eef8; padding:14px; border-radius:8px; overflow:auto; font-size:13px; }
    code { background:#eef2ff; padding:2px 6px; border-radius:4px; font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, "Roboto Mono", monospace; }
    .note { background:#fff8e6; border-left:4px solid #ffb020; padding:10px 14px; margin:12px 0; border-radius:6px; }
    .ok { color: #059669; font-weight:600; }
    .kbd { background:#111827; color:#fff; padding:2px 6px; border-radius:4px; font-size:12px; }
    .footer { margin-top:22px; font-size:13px; color:#475569; }
    a { color:#065f46; text-decoration:none; }
    .section { margin-bottom:20px; }
    ul { margin-top:6px; }
  </style>
</head>
<body>
  <div class="container">
    <h1>Amifi Fintech Labs — Backend + AI Internship Assignment</h1>
    <p><strong>Project:</strong> Parse SMS / Email transaction messages → normalize → expose via FastAPI</p>

    <div class="section">
      <h2>Features</h2>
      <ul>
        <li>Parse unstructured SMS / email lines (amount, date, merchant, account, balance, type)</li>
        <li>FastAPI endpoints for parsing single message and parsing all messages from file</li>
        <li>Sample data in <code>data/email_sms.text</code></li>
        <li>Simple rule-based parser (regex) — TF-Lite stub interface can be added later</li>
        <li>Unit tests using <code>pytest</code></li>
      </ul>
    </div>

    <div class="section">
      <h2>Project structure</h2>
      <pre><code>

amifi_assignment/
│── src/
│ ├── main.py # FastAPI entry point
│ ├── db.py # SQLite setup
│ ├── parser.py # Regex-based message parsing
│ ├── classifier.py # classify(message) function
│ ├── goals.py # goal impact logic
│ └── models.py # SQL schema
│
│── data/
│ ├── sms.txt
│ └── email.txt
│
│── tests/
│ └── test_basic.py # small tests
│
│── README.md
│── DISCLOSURE.md
│── THREAT_MODEL.md

</code></pre>

</div>

    <div class="section">
      <h2>Installation & Setup</h2>
      <p>Open a terminal in the project root and run the commands below.</p>

      <h3>1. Create and activate virtual environment</h3>
      <pre><code># Windows

python -m venv venv
venv\Scripts\activate

# macOS / Linux

python3 -m venv venv
source venv/bin/activate
</code></pre>

      <h3>2. Install dependencies</h3>
      <pre><code>pip install -r requirements.txt</code></pre>

      <div class="note">
        If you don't have a <code>requirements.txt</code>, create one with:
        <pre><code>fastapi

uvicorn
pytest
</code></pre>

</div>
</div>

    <div class="section">
      <h2>Run the API</h2>
      <p>Start the server with:</p>
      <pre><code>uvicorn src.main:app --reload</code></pre>

      <p>By default the API will be available at <code>http://127.0.0.1:8000</code>. Open the interactive API docs at <code>/docs</code>:</p>
      <pre><code>http://127.0.0.1:8000/docs</code></pre>
    </div>

    <div class="section">
      <h2>API Endpoints</h2>

      <h3><code>GET /</code></h3>
      <p>Root welcome message.</p>
      <pre><code>Response:

{
"message": "Welcome to Amifi Assignment API 🚀"
}
</code></pre>

      <h3><code>POST /parse/</code></h3>
      <p>Parse a single raw message. Request body uses a JSON field named <code>message</code> (or follow your main.py schema).</p>
      <pre><code>Request JSON:

{ "message": "INR 5000 debited from your account XXXX1234 on 23-Sep at Amazon. Avl bal: INR 12000." }

Example response:
{
"transaction_type": "debit",
"amount": 5000,
"date": "2025-09-23",
"merchant": "Amazon",
"account": "XXXX1234",
"balance": 12000
}
</code></pre>

      <h3><code>GET /parse_all/</code></h3>
      <p>Reads every non-empty line in <code>data/email_sms.text</code> and returns parsed results for each.</p>
    </div>

    <div class="section">
      <h2>Sample parser (concept)</h2>
      <p>The parser is simple rule-based regex. Example implementation lives in <code>src/message_parser.py</code>. Minimal logic:</p>
      <pre><code>def parse_message(message: str) -> dict:
    # lower-case checks for "debited", "credited"
    # regex for "INR <amount>"
    # regex for account (last4 or AC ####)
    # extract merchant using 'at <merchant>' pattern
    # parse dates like 23-Sep or DD-MM-YYYY

</code></pre>

</div>

    <div class="section">
      <h2>Tests</h2>
      <p>Simple pytest tests are included in <code>tests/test_api.py</code>. Run:</p>
      <pre><code>pytest

# example output:

# collected 2 items

# tests/test_api.py .. [100%]

# 2 passed in 0.30s

</code></pre>

</div>

    <div class="section">
      <h2>Optional improvements (recommended)</h2>
      <ul>
        <li>Store parsed transactions in <code>SQLite</code> with upsert/idempotency using message hash.</li>
        <li>Add a <code>classify(message)</code> interface (TF-Lite ready) and a rule-based fallback.</li>
        <li>Compute goal impacts (savings reduced, bill due) and store in <code>goal_impacts</code> table.</li>
        <li>Mask PII in logs (last4 only) and keep secrets in <code>.env</code>.</li>
        <li>Add a <code>DISCLOSURE.md</code> and <code>THREAT_MODEL.md</code> for submission.</li>
      </ul>
    </div>

    <div class="section">
      <h2>Troubleshooting</h2>
      <ul>
        <li>If you see <code>ModuleNotFoundError: No module named 'parser'</code>, ensure:
          <ul>
            <li>File is named <code>message_parser.py</code> (avoid Python built-in names).</li>
            <li>Imports use <code>from src.message_parser import parse_message</code> when running <code>uvicorn src.main:app</code>.</li>
            <li><code>src/__init__.py</code> may be added to make src a package.</li>
          </ul>
        </li>
        <li>If FastAPI returns 404 at <code>/</code>, either add a root endpoint or use <code>/docs</code>.</li>
      </ul>
    </div>

    <div class="section">
      <h2>Author & Submission</h2>
      <p><strong>Your Name</strong> — Prepare a zip/repo containing:</p>
      <ul>
        <li><code>/src</code> code</li>
        <li><code>/data/email_sms.text</code> sample</li>
        <li><code>/tests</code> with tests</li>
        <li><code>README.html</code> (this file)</li>
        <li><code>DISCLOSURE.md</code> and <code>THREAT_MODEL.md</code></li>
      </ul>
      <p>Record a 2–3 minute Loom screen recording (or screenshots) showing <code>/docs</code> and the parse endpoints working.</p>
    </div>

    <div class="section footer">
      <div>Questions or want me to generate any of the missing files (<code>requirements.txt</code>, <code>tests/test_api.py</code>, <code>src/message_parser.py</code>) automatically? Reply and I’ll provide them.</div>
      <div style="margin-top:10px">Good luck — you’ve already got the core working. Finish docs + tests + disclosure and you're set to submit. <span class="ok">✅</span></div>
    </div>

  </div>
</body>
</html>
