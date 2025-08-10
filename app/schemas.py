from pydantic import BaseModel
from typing import List, Optional, Union
import enum

class AnalysisRequest(BaseModel):
    questions: str
    files: Optional[List[UploadFile]] = None

class ResponseFormat(str, enum.Enum):
    JSON = "json"
    CSV = "csv"
    IMAGE = "image"

class AnalysisResponse(BaseModel):
    answers: List[Union[str, dict]]
    format: ResponseFormat = ResponseFormat.JSON