# citadel_ai
**Project Setup**
Prerequisites
Python 3.10 or higher
Node.js 18 or higher
Git installed
PostgreSQL installed (or access to a hosted instance)
Pinecone account and API key

1. Clone the repository
2. Backend Setup (FastAPI)
Move into the backend folder:
cd backend
Create and activate a virtual environment.
Windows:
python -m venv venv
venv\Scripts\activate
Mac / Linux:
python3 -m venv venv
source venv/bin/activate
Install dependencies:
pip install -r requirements.txt
Create an .env file in the backend directory
Run the backend server:
uvicorn main:app --reload
The backend will be available at:
http://localhost:8000
3. Frontend Setup (Next.js)
Move to the frontend folder:
cd ../frontend
Install dependencies:
npm install
Start the development server:
npm run dev
The application will run at:
http://localhost:3000

**System Workflow**: 
The CITATDEL-AI platform follows a structured, evidence-driven workflow designed to ensure reliability, transparency, and safe decision-making.
1. User Request Flow
The user accesses the web application through a browser.
The user logs in and submits an investment query or company/topic name.
The request is securely forwarded to the backend API for processing.
2. Data Ingestion and Preparation
The system automatically collects documents from trusted financial sources, reports, news portals, and research databases.
Docling extracts structured text from PDFs and documents.
Content is cleaned, normalized, chunked, and annotated with metadata such as source, timestamp, and credibility indicators.
3. Retrieval and Evidence Selection
The user query is converted into vector embeddings.
Relevant information is retrieved from:
Pinecone (vector database) for semantic search
PostgreSQL (evidence store) for references and citations
Transformer-based re-ranking prioritizes the most relevant, recent, and credible evidence.
4. Trust, Safety, and Verification
Before generating a response, the platform performs validation checks:
Detection of manipulated or suspicious documents
Cross-source contradiction analysis
Penalization of weak or unreliable data
Removal of unsupported statements
If sufficient trustworthy evidence is not available, the system refuses to provide a recommendation.
5. AI Reasoning and Response Generation
Verified evidence is provided to the AI reasoning layer.
The model generates insights strictly based on retrieved evidence.
The citation controller attaches references and quoted evidence.
The confidence engine computes and displays a confidence score for the response.
The final output contains:
i) or recommendation
ii)Explanation
iii)Evidence citations
iv)Confidence level
6. Delivery and Continuous Improvement
The backend returns the response to the frontend interface.
Users review insights, citations, and confidence scores.
System logs are analyzed to continuously improve retrieval quality, reliability, and performance.
User → Web Application → Backend API → Document Ingestion → Vector Search → Evidence Store → Verification and Trust Layer → AI Reasoning → Citations and Confidence → User Interface

**USAGES**
1. Start the application
Ensure both backend and frontend are running.
Backend:
uvicorn main:app --reload
Frontend:
npm run dev
2. Open the web application
Open the browser and go to:
http://localhost:3000
3. Sign up or log in
Create an account or log in with existing credentials.
4. Submit an investment query
Type any investment-related question or company name in the search box.
Examples:
Is Reliance a safe long term investment?
Should I buy HDFC Bank shares?
What are the risks in investing in Tata Motors?
Click Submit.
5. View results
The system displays:
Evidence-backed insight
Explanation of reasoning
Citations and reference sources
Confidence score
If reliable evidence is not available, the system clearly indicates that it cannot provide a recommendation.

<img width="491" height="1154" alt="image" src="https://github.com/user-attachments/assets/1a85e64f-0694-4636-a3b9-52d8a0f65a87" />
