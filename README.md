# Data Analyst Agent API

A FastAPI-based data analysis service that uses LLMs to source, prepare, analyze, and visualize data. The API can handle various data formats, web scraping, and complex analytical queries.

## Features

- **Data Analysis**: Process CSV, JSON, and Parquet files
- **Web Scraping**: Automatically scrape Wikipedia tables and other web content
- **Visualization**: Generate charts and plots with base64 encoding
- **LLM Integration**: Use OpenAI GPT models for complex analysis
- **DuckDB Support**: Handle large datasets and external data sources
- **Timeout Protection**: Ensures responses within 3 minutes
- **File Upload**: Accept multiple file types via multipart form data

## API Endpoint

```
POST /api/
```

### Request Format

The API accepts a POST request with multipart form data:

```bash
curl "https://your-domain.com/api/" \
  -F "questions.txt=@questions.txt" \
  -F "data.csv=@data.csv" \
  -F "image.png=@image.png"
```

**Required:**
- `questions.txt` - Contains the analysis questions (always required)

**Optional:**
- Any additional data files (CSV, JSON, Parquet, images, etc.)

### Response Format

Returns a JSON array of answers corresponding to each question:

```json
[
  "Answer to question 1",
  "Answer to question 2",
  "data:image/png;base64,iVBORw0KG...",
  "Answer to question 4"
]
```

## Example Questions

### Wikipedia Scraping
```
Scrape the list of highest grossing films from Wikipedia. It is at the URL:
https://en.wikipedia.org/wiki/List_of_highest-grossing_films

1. How many $2 bn movies were released before 2000?
2. Which is the earliest film that grossed over $1.5 bn?
3. What's the correlation between the Rank and Peak?
4. Draw a scatterplot of Rank and Peak along with a dotted red regression line through it.
```

### Data Analysis
```
1. How many rows are in the dataset?
2. What is the correlation between columns x and y?
3. Create a histogram of column z
4. Plot a scatterplot of x vs y with a regression line
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Project2
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set environment variables:
```bash
export OPENAI_API_KEY="your-openai-api-key"
```

4. Run the application:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Docker Deployment

1. Build the image:
```bash
docker build -t data-analyst-agent .
```

2. Run the container:
```bash
docker run -p 8000:8000 -e OPENAI_API_KEY="your-key" data-analyst-agent
```

## Testing

Run the test suite:
```bash
pytest tests/
```

## Architecture

- **`main.py`**: FastAPI application with endpoint definitions
- **`analyzer.py`**: Core data analysis logic with LLM integration
- **`scraper.py`**: Web scraping functionality for Wikipedia and other sites
- **`utils.py`**: Utility functions for file handling and visualization
- **`schemas.py`**: Pydantic models for request/response validation

## Data Sources Supported

- **Local Files**: CSV, JSON, Parquet
- **Web Scraping**: Wikipedia tables, general web content
- **External APIs**: S3-compatible storage (DuckDB integration)
- **Large Datasets**: Indian High Court judgments, etc.

## Visualization Features

- Scatterplots with regression lines
- Histograms and distribution plots
- Base64 encoded PNG output
- Customizable styling (colors, line styles)
- Automatic column detection

## Performance

- **Response Time**: Guaranteed under 3 minutes
- **Timeout**: 2.5-minute internal timeout for analysis
- **Memory**: Efficient pandas and DuckDB operations
- **Scalability**: Async processing with FastAPI

## Error Handling

- Input validation for required files
- Graceful fallback for failed scraping
- Comprehensive error messages
- Automatic cleanup of temporary files

## Security

- File type validation
- Temporary file handling
- API key management via environment variables
- Input sanitization

## License

MIT License - see LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## Support

For issues and questions, please open an issue on GitHub. 