import base64
import tempfile
import os
from io import BytesIO
from typing import Dict, List
from fastapi import UploadFile
import matplotlib.pyplot as plt

def save_uploaded_files(files: List[UploadFile]) -> Dict[str, str]:
    """Save uploaded files to temporary files"""
    file_paths = {}
    for file in files:
        suffix = os.path.splitext(file.filename)[1]
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            content = file.file.read()
            temp_file.write(content)
            file_paths[file.filename] = temp_file.name
    return file_paths

def cleanup_files(file_paths: Dict[str, str]):
    """Clean up temporary files"""
    for path in file_paths.values():
        try:
            os.unlink(path)
        except:
            pass

def fig_to_base64(fig: plt.Figure) -> str:
    """Convert matplotlib figure to base64 encoded image"""
    buf = BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight', dpi=100)
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return f"data:image/png;base64,{img_str}"

def parse_questions(questions_text: str) -> List[str]:
    """Parse questions.txt content into individual questions"""
    questions = []
    lines = questions_text.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Check if line starts with a number followed by dot or parenthesis (new question)
        if line and line[0].isdigit():
            # Look for the next character after the number
            if len(line) > 1 and line[1] in ('.', ')'):
                # Extract the question text (skip the number and separator)
                question_text = line[2:].strip()
                if question_text:
                    questions.append(question_text)
            elif len(line) > 2 and line[1:3] in ('. ', ') '):
                # Handle cases like "1. " or "1) "
                question_text = line[3:].strip()
                if question_text:
                    questions.append(question_text)
    
    return questions