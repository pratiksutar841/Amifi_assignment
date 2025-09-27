<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body>

<h1>⚡ Amifi Backend + AI Internship Assignment</h1>

<h2>📌 Project Objective</h2>
<p>
The goal of this project is to build a <b>FastAPI-based backend</b> that can <b>parse messages</b> (emails/SMS) and extract structured information such as <b>sender, receiver, amount, date, transaction type</b>, etc. <br>
It demonstrates skills in <b>backend development, NLP parsing, testing, and documentation</b>.
</p>

<hr>

<h2>🧠 Problem Statement</h2>
<p>
Financial institutions often receive large volumes of <b>emails and SMS alerts</b> containing unstructured text. Manually processing these messages is inefficient.  
This project provides an <b>API service</b> that can automatically parse such text into structured JSON format for downstream use.
</p>

<hr>

<h2>📂 Project Structure</h2>
<pre>
  
amifi_assignment/
│── src/
│   ├── main.py          # FastAPI entry point
│   ├── db.py            # SQLite setup
│   ├── parser.py        # Regex-based message parsing
│   ├── classifier.py    # classify(message) function
│   ├── goals.py         # goal impact logic
│   └── models.py        # SQL schema
│
│── data/
│   ├── sms.txt
│   └── email.txt
│
│── tests/
│   └── test_basic.py    # small tests
│
│── README.md
│── DISCLOSURE.md
│── THREAT_MODEL.md

</pre>

<hr>

<h2>🛠️ Tools & Technologies</h2>
<ul>
  <li><b>Backend Framework:</b> FastAPI</li>
  <li><b>Server:</b> Uvicorn (ASGI)</li>
  <li><b>Language:</b> Python 3.10+</li>
  <li><b>Libraries:</b> re (Regex), Pydantic</li>
  <li><b>Testing:</b> pytest</li>
  <li><b>Version Control:</b> Git & GitHub</li>
</ul>

<hr>

<h2>📊 Methodology</h2>
<ol>
  <li><b>Message Parsing Logic</b>
    <ul>
      <li>Use <b>regular expressions (Regex)</b> to detect amount, date, sender, receiver</li>
      <li>Normalize text for consistent parsing</li>
    </ul>
  </li>
  <li><b>Backend API Development</b>
    <ul>
      <li>Created <b>/parse</b> endpoint → parses single message</li>
      <li>Created <b>/parse_all</b> endpoint → parses all messages from <code>data/</code> folder</li>
      <li>Added <b>Swagger UI</b> for testing (<code>/docs</code>)</li>
    </ul>
  </li>
  <li><b>Testing</b>
    <ul>
      <li>Unit tests for parsing logic</li>
      <li>API tests using <b>pytest + FastAPI TestClient</b></li>
    </ul>
  </li>
  <li><b>Documentation</b>
    <ul>
      <li><b>README.md:</b> Project setup & usage</li>
      <li><b>DISCLOSURE.md:</b> AI/3rd-party usage declaration</li>
      <li><b>THREAT_MODEL.md:</b> Security & risk considerations</li>
    </ul>
  </li>
</ol>

<hr>

<h2>🚀 How to Run Locally</h2>
<ol>
  <li>Clone this repository
    <pre>git clone https://github.com/your-username/amifi-assignment.git</pre>
  </li>
  <li>Navigate to the project folder
    <pre>cd amifi-assignment</pre>
  </li>
  <li>Create & activate virtual environment
    <pre>
python -m venv venv
venv\Scripts\activate   # (Windows)
source venv/bin/activate  # (Mac/Linux)
    </pre>
  </li>
  <li>Install dependencies
    <pre>pip install -r requirements.txt</pre>
  </li>
  <li>Run the FastAPI app
    <pre>uvicorn src.main:app --reload</pre>
  </li>
  <li>Open Swagger UI to test endpoints
    <pre>http://127.0.0.1:8000/docs</pre>
  </li>
</ol>

<hr>

<h2>📌 API Endpoints</h2>
<ul>
  <li><b>GET /</b> → Welcome message</li>
  <li><b>POST /parse</b> → Parse a single message (input: text string)</li>
  <li><b>GET /parse_all</b> → Parse all sample messages from <code>data/</code></li>
</ul>

<hr>

<h2>📈 Key Results</h2>
<ul>
  <li>Successfully parses <b>emails and SMS</b> into JSON format</li>
  <li>Supports <b>amount, date, sender, receiver</b> extraction</li>
  <li>Fast response time using <b>FastAPI</b></li>
</ul>

<hr>

<h2>📷 Screenshots</h2>
<p align="center">
  <img src="https://fastapi.tiangolo.com/img/index/index-01-swagger-ui-simple.png" 
  alt="FastAPI Swagger UI" width="800">
</p>

<hr>

<h2>🙋‍♂️ Author</h2>
<p>
<b>Pratik Prashant Sutar</b><br>
Backend + AI Internship Candidate<br>
GitHub: <a href="https://github.com/pratiksutar841">pratiksutar841</a><br>
LinkedIn: <a href="https://www.linkedin.com/in/pratik-sutar-/">Pratik Sutar</a>
</p>

</body>
</html>
