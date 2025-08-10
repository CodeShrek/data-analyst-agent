from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.responses import JSONResponse
from typing import List
import os
import asyncio
from dotenv import load_dotenv
from .analyzer import DataAnalyzer
from .utils import save_uploaded_files, cleanup_files, parse_questions

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Data Analyst Agent API",
    description="API for analyzing data using LLMs via AI Pipe",
    version="1.0.0"
)

# Initialize analyzer with AI Pipe configuration
aipipe_token = os.getenv("AIPIPE_TOKEN")
if not aipipe_token:
    print("⚠️  WARNING: AIPIPE_TOKEN not found in environment variables.")
    print("   The application will work for simple data analysis but LLM features will be limited.")
    print("   Create a .env file with your AIPIPE_TOKEN for full functionality.")
    
analyzer = DataAnalyzer(api_key=aipipe_token)

@app.post("/api/")
async def analyze_data(files: List[UploadFile] = File(...)):
    file_paths = {}  # Initialize file_paths to avoid UnboundLocalError
    try:
        # Validate input
        if not files or not any(f.filename == "questions.txt" for f in files):
            return JSONResponse(
                status_code=400,
                content={"detail": "questions.txt file is required"}
            )
        
        # Save uploaded files
        file_paths = save_uploaded_files(files)
        
        # Get questions
        with open(file_paths["questions.txt"]) as f:
            questions = f.read()
        
        # Analyze with timeout (2.5 minutes to ensure response within 3 minutes)
        try:
            answers = await asyncio.wait_for(
                asyncio.to_thread(analyzer.analyze, questions, file_paths),
                timeout=150.0  # 2.5 minutes
            )
        except asyncio.TimeoutError:
            return JSONResponse(
                status_code=408,
                content={"detail": "Analysis timed out. Please try with simpler questions."}
            )
        
        # Return answers directly as array (not wrapped in dictionary)
        return answers
            
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"detail": str(e)}
        )
    finally:
        cleanup_files(file_paths)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}