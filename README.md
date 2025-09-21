# 🤖 DocX Legal AI
# Generative AI for Demystifying Legal Documents

LegalEaseAI is an open-source project that simplifies complex legal documents into clear, actionable guidance using Generative AI. Whether you're decoding an Income Tax notice, understanding a rental agreement, or applying for a government job, this tool helps you make informed decisions — without needing a law degree.

---

## 🚀 Features

- 📄 **Upload Legal Documents** (PDF, DOCX, scanned images)
- 🧠 **AI-Powered Simplification** using Hugging Face Transformers
- 🗣️ **Multilingual Output** (English, Hindi, Marathi)
- 💬 **Interactive Q&A Assistant** for clause-specific queries
- ⚠️ **Compliance Alerts** for deadlines, missing forms, and risky terms
- 📥 **Download Simplified Summary** or share via email

---


# 🖥️ Website – Landing Page

The frontend of DocX Legal AI offers a clean and modern interface:

✨ At the top, a navigation bar provides links to Features, About, FAQ, Contact, and a Login button.
🔍 A search bar allows quick lookup of legal terms.
🎨 The main banner proudly displays DOCX LEGAL AI with the tagline “Legal docs made simple” and a friendly robot icon.
📢 Below, users are introduced to the core feature: “Simplify Your Legal Documents”, highlighting uploads and AI-powered simplification.

---

# ⚙️ Backend – FastAPI API

The backend runs on FastAPI with the following setup:

 Title: DocX Legal AI API
 Description: AI-powered legal document simplification service
 Version: 1.0.0
 Logging enabled at INFO level.
 CORS middleware configured for cross-platform requests.

---

## 🛠️ Tech Stack

| Layer         | Tools Used                          |
|--------------|-------------------------------------|
| Frontend      | HTML, CSS, JavaScript, Streamlit    |
| Backend       | Python, Flask, FastAPI              |
| AI Models     | Hugging Face Transformers (BART, T5)|
| OCR           | Tesseract OCR                       |
| Hosting       | Render, GitHub Pages                |

---

## 📂 Folder Structure


<img width="1024" height="1024" alt="Screenshort12" src="https://github.com/user-attachments/assets/5b9c320d-2dca-4701-ba6f-c013264fcdea" />


# 🚀 docx-legal-ai

The "docx-legal-ai" project is an AI-powered backend service that simplifies legal documents into more understandable language. Built with **FastAPI**, the application provides a clean, scalable, and production-ready REST API. It uses **SQLite** as the database, with asynchronous support through **aiosqlite**, and leverages environment variables managed via **dotenv** for secure configuration.

The API has been initialized with the title **DocX Legal AI API**, description *"AI-powered legal document simplification service"*, and version **1.0.0**. Logging is configured at the `INFO` level, which helps track incoming requests and system activity. Additionally, **CORS middleware** is enabled to allow cross-origin requests, ensuring smooth communication with frontend clients, mobile applications, or third-party services.

When running the application, the server exposes key endpoints such as:

* `/docs` → Swagger UI, providing interactive documentation and live testing of API endpoints.
* `/redoc` → Alternative ReDoc API documentation.
* `/openapi.json` → Machine-readable schema for API integrations.

Each of these endpoints responds with a **200 OK** status, confirming the API is live and operational. Developers and testers can easily explore the API using these endpoints.

---

<img width="1920" height="1080" alt="Screenshot (18)" src="https://github.com/user-attachments/assets/26f07de3-00d8-4c29-8d3c-29d9b398325a" />

## 🚀 Getting Started

### . Clone the Repository

```bash
git clone https://github.com/your-username/docx-legal-ai.git
cd docx-legal-ai
```

### . Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  
venv\Scripts\activate      
```

### . Install Dependencies

```bash
pip install -r requirements.txt
```

### . Set Up Environment Variables

Create a `.env` file in the project root and add your configurations

### . Access the API

* OpenAPI Schema → [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json)

---

## 📌 Features

* AI-powered legal document simplification.
* FastAPI backend with asynchronous database support.
* Interactive API documentation with Swagger and ReDoc.
* Environment variable support for secure configuration.
* CORS-enabled API for cross-platform integration.

---

## 🐳 Docker Compose Configuration: MySQL Service with Custom Network & Volumes

<img width="1918" height="918" alt="brave_screenshot_console cloud google com" src="https://github.com/user-attachments/assets/41277783-763e-4b7a-afdc-75e94fdc9723" />

---


This `docker-compose.yml` file sets up a **MySQL database container** using Docker Compose version `3.1`. It includes a custom bridge network, multiple persistent volumes, and environment variables for secure initialization. Designed for modularity and scalability, this configuration is suitable for local development, cloud deployment, or integration into larger microservices architectures.

---

### 🔧 Services

#### `db`
- **Image:** `mysql` (official MySQL container)
- **Restart Policy:** `always` – ensures the container restarts automatically on failure or reboot
- **Ports:** `3306:3306` – exposes MySQL's default port to the host
- **Environment Variables:**
  - `MYSQL_ROOT_PASSWORD: root` – sets the root password for MySQL
- **Networks:**
  - Connected to `dbnet` for isolated communication
- **Volumes:**
  - Mounts `dbdata` to `/var/lib/mysql` for persistent database storage

---

### 🌐 Networks

#### `dbnet`
- **Driver:** `bridge` – creates an isolated network for container communication
- **IPAM Configuration:**
  - **Subnet:** `172.28.0.0/16` – defines a custom IP range for containers in this network

---

### 📦 Volumes

These volumes are defined for data persistence, backup strategies, and future scalability:

| Volume Name | Purpose / Notes |
|-------------|------------------|
| `dbdata`    | Primary volume for MySQL data (`/var/lib/mysql`) |
| `dbstore`   | Additional local volume (reserved for future use or backup) |
| `dbstore1`  | Additional local volume |
| `dbstore2`  | Additional local volume |
| `dbstore3`  | Additional local volume |

All volumes use the default `local` driver, ensuring data is stored on the host machine.

---

### ✅ Use Case

This setup is ideal for:
- Local development environments requiring persistent MySQL storage
- Cloud-native apps using GCP, OCI, or other platforms
- Hackathon projects or prototypes needing quick database deployment
- Modular systems where multiple volumes and networks support scalability

---

<img width="1920" height="1080" alt="Screenshot (19)" src="https://github.com/user-attachments/assets/c2d6e384-130e-49ff-b213-0f3defb1e181" />



The DocX Legal AI website provides a clean and modern landing page designed to introduce users to the platform. At the top, the navigation bar includes links to key sections such as Features, About, FAQ, Contact, and a highlighted Login button, making it easy for users to explore the service. A prominent search bar is placed in the header, allowing visitors to search for legal terms directly from the homepage.

The main banner displays the project name, DOCX LEGAL AI, in bold pink text on a purple gradient background, giving the website a professional yet approachable appearance. On the left side, a small illustration emphasizes the tagline “Legal docs made simple” with a friendly robot icon, reinforcing the AI-powered theme of the platform.

Below the banner, the page highlights the core service with the heading “Simplify Your Legal Documents”. It explains that users can upload PDFs, DOCX, or images of legal documents and receive AI-powered simplification in multiple languages. This immediately communicates the value proposition of the platform: making complex legal documents easier to understand.

---

# 🔐 User Authentication – Login & Registration

The DocX Legal AI platform includes a secure login and registration system for user management. This allows users to create accounts, log in, and securely access AI-powered legal document simplification services.


<img width="1920" height="1080" alt="Screenshot (26)" src="https://github.com/user-attachments/assets/2838749a-b1d2-4b5d-9484-a3c1c0343f46" />

📝 Registration Page

👤 Full Name input field for personal identification.
📧 Email Address field to uniquely identify each user.
🔑 Password and Confirm Password fields to ensure account security.
✅ A Create Account button to register new users.
📜 Links to Terms of Service and Privacy Policy for compliance.
🔑 Login Page

Users who already have an account can log in with Email and Password.

🔐 Once authenticated, they can access protected features of the platform.
This ensures that only registered users can make use of the advanced document simplification services, providing both security and personalized experience.

---

## Key Features of the Content:

<img width="1920" height="1080" alt="Screenshot (21)" src="https://github.com/user-attachments/assets/a881f17e-2a5e-4759-bfc0-b4eaa6bd16ba" />
<img width="1920" height="1080" alt="Screenshot (22)" src="https://github.com/user-attachments/assets/d03990dd-62b5-4d7c-8100-ea0bf82b5490" />

🎯 Aligned with Your Design: Matches the features shown in your screenshots (AI Document Analysis, Multi-language Support, Interactive Q&A, etc.)
📱 User-Focused: Written for non-legal professionals who need to understand complex legal documents
🇮🇳 India-Specific: Emphasizes support for Indian legal system, Hindi/Marathi languages, and local context
🔒 Security-Conscious: Addresses privacy and security concerns prominently
💼 Professional Tone: Maintains credibility while being accessible
Content Includes:

Complete home page with hero section and feature previews
Detailed features page content (expanding on your existing design)
Comprehensive about page with company story and team info
FAQ section covering common user questions
Contact page with multiple support channels
Legal pages (privacy, terms, disclaimer)
Dashboard/account pages for user management

---

# 🌟 Content Highlights:

<img width="1920" height="1080" alt="Screenshot (23)" src="https://github.com/user-attachments/assets/8fed9f6a-9845-48fe-84e1-014a185d774a" />


Engaging Emojis: Strategic use of emojis to make legal content more approachable
Cultural Sensitivity: Each language section reflects the cultural context of its speakers
Clear Benefits: Specific advantages highlighted for each language group
Practical Examples: Real-world scenarios users can relate to
Call-to-Action: Encouraging users to try the service

💡 Writing Style:

Conversational Tone: Friendly and accessible, not intimidating
Problem-Solution Format: Addresses common pain points with clear solutions
Trust Building: Emphasizes security, accuracy, and professional quality
Local Relevance: References Indian legal system and regional practices

---

## 📱 Interactive Elements:

<img width="1920" height="1080" alt="Screenshot (24)" src="https://github.com/user-attachments/assets/0d94fbe1-c752-4b18-903d-eb117ac33dd0" />

Welcome messages for different stages
Sample question-answer pairs covering common legal queries
Error handling and limitation messages
Multilingual support examples

# 💬 Conversation Types:

Document Analysis Results - What the AI finds after processing
Rights & Obligations - User's legal rights explained simply
Financial Details - Salary, benefits, and fee breakdowns
Policy Questions - Working hours, leave policies, etc.
Warning Clauses - Important penalties or restrictions

#🌟 Special Features:

Emoji Integration - Makes legal content more approachable
Structured Responses - Easy-to-scan information with bullet points
Cultural Sensitivity - Hindi/Marathi examples for Indian users
Professional Tone - Maintains credibility while being friendly
Clear Limitations - Explains what the AI can/cannot do

#💡 User Experience Elements:

Quick question suggestions
Progress indicators during analysis
Pro tips for better interactions
Error messages that guide users

---

# 🎯 Main "Connect to What Counts" Section:

<img width="1920" height="1080" alt="Screenshot (25)" src="https://github.com/user-attachments/assets/9a0197bb-21d7-48b4-bbd4-2e5fcb4e76a6" />



Compelling CTA copy with statistics and social proof
Clear value proposition emphasizing accessibility and speed
Trust indicators (50K+ documents, 4.9/5 rating)
Regional focus highlighting Indian legal system support

#📋 Expanded Legal Disclaimer:

Comprehensive coverage of what the service does/doesn't provide
Clear limitations and user responsibilities
Legal protection for the company
User guidance on when to seek professional help

#🏛️ Complete Legal Pages:

Privacy Policy - Data collection, retention, security measures
Terms of Service - User responsibilities, limitations, billing
FAQ - Common questions about security, accuracy, usage
Contact Page - Multiple contact channels and company details
About Us - Company story, mission, team, achievements

#🔒 Trust & Security Elements:

Professional certifications (ISO 27001, SOC 2)
Legal compliance with Indian laws
Partnership details with legal institutions
Emergency contact information

---

# Step-by-Step — How **DocX Legal AI** Works

Below are two clear, step-wise explanations: first the **user journey** (what a person does on the site), then the **system pipeline** (what the backend does after each action). Each step is a short paragraph so you can copy-paste into docs or README.

---

## User Journey — Step by Step 🧭

1. **Open the Home Page & Learn (Hero) 🏠**
   The user lands on the DocX Legal AI homepage and immediately sees the headline *“Simplify Legal Documents with AI”*, a short subheadline, and two CTAs: **Upload Document** (primary) and **Try Demo** (secondary). They can also explore features, FAQ, About and Contact from the top navigation.

2. **Sign Up / Log In 🔐**
   If the user wants full access, they click **Login** or **Register**. The registration form collects name, email, password, and optional company details. After verifying their email (if configured), they are signed in and issued a session or token to access protected features like document history and dashboard.

3. **Upload Document (Drag & Drop or Browse) 📤**
   The user clicks **Upload Document** and drags a file or browses to select a PDF, DOCX, JPG, or PNG. The UI shows accepted file types and size limits (e.g., Free: up to 10MB, Premium: up to 50MB). User can also choose language preference for output (English / Hindi / Marathi).

4. **Start Analysis & Watch Progress ⏳**
   After upload, the UI shows a progress indicator (processing, analyzing). For larger files the user sees estimated time (most docs finish in \~30–60s). The user can continue to the dashboard or wait in a modal to see immediate results.

5. **View Results — Side-by-Side 🔍 / Interactive Q\&A 💬**
   When analysis completes, users see a side-by-side view with original document on one pane and simplified text on the other. They can click any clause to get a detailed explanation, ask follow-up questions using the Q\&A chat widget, or request translations into supported languages.

6. **Export & Share ⬇️**
   The user can download the simplified summary (PDF/Word/HTML), share via email or export to team members. They can also save the analysis to their Document History (if logged in) or re-run the analysis with different options.

7. **Manage Account & Billing ⚙️**
   In the Dashboard the user can see document history, subscription plan, usage stats, billing/invoices, and privacy settings. Premium users can run batch analyses and access additional features (risk assessment, clause extraction).

---

## System Pipeline — What Happens Behind the Scenes ⚙️

1. **Receive Upload & Authenticate 📨🔒**
   The frontend sends the file to the backend via an authenticated API endpoint (e.g., `POST /api/v1/documents`). Authentication is checked (session or JWT). The file is validated (type, size), scanned for viruses (optional), and temporarily stored in a secure storage location.

2. **Preprocessing & OCR (if image/PDF) 🧹**
   If the uploaded file is an image or scanned PDF, the system runs OCR (e.g., Tesseract or cloud OCR) to extract text. DOCX/PDF text extraction uses library parsers to preserve paragraphs and section headings. The system normalizes whitespace and preserves clause boundaries where possible.

3. **Document Parsing & Clause Segmentation ✂️**
   The parser splits the document into logical units (clauses, sections, definitions). It tags headings, dates, parties, and key-value fields. This segmentation is crucial for the side-by-side view and clause-level explanations.

4. **NLP Analysis & Clause Extraction 🤖**
   The core AI pipeline runs NLP models to: identify clause types (e.g., indemnity, termination), extract entities (names, dates, amounts), and flag potentially risky or unusual terms. This stage may include rule-based checks plus ML classifiers trained on legal corpora.

5. **Simplification / Rewriting with LLM ✍️**
   For each clause or paragraph, a language model rewrites the legal text into plain language. The model is prompted with instructions like “Simplify this clause for a non-lawyer while retaining legal meaning.” If translations are requested, a translation model or multilingual LLM produces the target language output.

6. **Contextual Q\&A & Evidence Indexing 📚**
   The system builds an index (vector embeddings) of the document text to power the interactive Q\&A. When the user asks a question, the Q\&A engine searches the embeddings, retrieves relevant clauses, and generates a concise answer with references (e.g., “See clause 4.2”).

7. **Risk Assessment & Additional Features ⚠️**
   Optional modules run risk scoring, compliance checks, timeline extraction (dates & deadlines), and summarization. These produce metadata displayed in the UI: risk highlights, a list of important dates, and suggested next steps.

8. **Storage, Export & Automatic Deletion 🗂️🧼**
   Results (simplified text, metadata) are stored per the user’s privacy settings. The system generates downloadable files (PDF/Word/HTML) and emails or sharing links if requested. Uploaded documents are securely deleted after analysis if the policy demands temporary processing; otherwise they are stored with encryption and governed by the user’s privacy settings.

9. **Notifications & Audit Logging 📫**
   The user receives notifications (UI, email) when processing completes. The system logs the operation (for debugging, analytics, and audit) while keeping personal data encrypted and access-controlled.

---

## Security & Privacy Highlights 🔐

* **Encryption:** Files are transmitted over HTTPS and stored encrypted at rest.
* **Data Deletion:** By default, uploaded files are deleted after analysis unless the user saves them.
* **Access Control:** Authenticated APIs protect user data — tokens/sessions managed securely.
* **Compliance:** Privacy & Terms pages explain data usage, third-party services, and user rights.

---

## Dashboard, Team & Admin Features 🧑‍💼

* **Document History:** Users view past analyses, re-run jobs, or export old results.
* **Team Sharing & Comments:** Users can share results with teammates, add comments on specific clauses, and maintain a version history.
* **Billing & Limits:** Free tier limits (e.g., 3 docs/month, 10MB), premium tier includes batch processing and higher size limits.

---

## Troubleshooting & Expectations 🛠️

* **Typical processing time:** Most documents finish in \~30–60 seconds; long or scanned docs take longer.
* **If processing fails:** UI shows an error with retry option; backend logs provide diagnostics.
* **Quality note:** AI simplification is high-quality but not legal advice—include disclaimers.

---X---

