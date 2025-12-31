# Book Recommendation LLM API

A simple Python server that uses GroqCloud's **FREE** API to generate personalized book recommendations based on user preferences.

## Features

- Single POST endpoint that accepts book preference prompts
- Returns 9 book recommendations in structured JSON format
- **100% FREE** - No credit card required!
- CORS-enabled for Angular frontend integration
- Simple and easy to understand code
- Fast responses using Groq's optimized infrastructure

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Your FREE Groq API Key

1. Visit: https://console.groq.com/
2. Sign up for a free account (no credit card needed!)
3. Go to API Keys section and create a new API key

### 3. Configure API Key

1. Copy the `env.example` file to `.env`:
   ```bash
   copy env.example .env
   ```
   (On Mac/Linux use: `cp env.example .env`)

2. Add your Groq API key to the `.env` file:
   ```
   GROQ_API_KEY=gsk_your-actual-key-here
   ```

### 3. Run the Server

```bash
python main.py
```

The server will start on `http://localhost:8000`

## API Endpoints

### POST /api/generate

Send a book preference prompt and receive 9 personalized book recommendations.

**Request:**
```json
{
  "prompt": "I love science fiction books with time travel and adventure"
}
```

**Response:**
```json
{
  "books": [
    {
      "title": "The Time Machine",
      "author": "H.G. Wells",
      "genre": "Science Fiction",
      "year": 1895,
      "description": "A classic tale of time travel to the distant future",
      "rating": 4.5
    },
    {
      "title": "11/22/63",
      "author": "Stephen King",
      "genre": "Science Fiction",
      "year": 2011,
      "description": "A teacher travels back to prevent JFK's assassination",
      "rating": 4.3
    }
    // ... 7 more books
  ]
}
```

**Book Object Structure:**
- `title` (string) - The book's title
- `author` (string) - The author's name
- `genre` (string) - The book's genre
- `year` (integer) - Publication year
- `description` (string) - Brief description (1-2 sentences)
- `rating` (float) - Rating out of 5.0

### GET /

Health check endpoint to verify the server is running.

**Response:**
```json
{
  "message": "LLM API is running",
  "status": "healthy"
}
```

## Testing the API

### Using cURL:

```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d "{\"prompt\": \"I enjoy mystery novels with strong female protagonists\"}"
```

### Example Prompts to Try:

- "I love science fiction books with time travel and adventure"
- "Recommend me mystery novels with strong female protagonists"
- "I'm interested in historical fiction set during World War II"
- "Give me fantasy books similar to Harry Potter"
- "I want to read classic literature from the 19th century"

### Using the Browser:

Visit `http://localhost:8000/docs` to access the interactive API documentation (Swagger UI).

## Integration with Angular

### TypeScript Interface:

```typescript
export interface Book {
  title: string;
  author: string;
  genre: string;
  year: number;
  description: string;
  rating: number;
}

export interface BookRecommendationsResponse {
  books: Book[];
}
```

### Angular Service:

```typescript
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export class BookRecommendationService {
  private apiUrl = 'http://localhost:8000/api/generate';

  constructor(private http: HttpClient) {}

  getRecommendations(prompt: string): Observable<BookRecommendationsResponse> {
    return this.http.post<BookRecommendationsResponse>(this.apiUrl, {
      prompt: prompt
    });
  }
}
```

### Example Component Usage:

```typescript
// In your component
getBookRecommendations() {
  const userPrompt = "I love science fiction with space exploration";
  
  this.bookService.getRecommendations(userPrompt).subscribe({
    next: (response) => {
      this.books = response.books; // Array of 9 books
      console.log(`Received ${this.books.length} recommendations`);
    },
    error: (error) => console.error('Error:', error)
  });
}
```

## Why Groq?

- **Completely FREE** - No credit card required
- **Fast** - Groq's infrastructure is optimized for speed
- **Easy** - Compatible with OpenAI's API format
- **Perfect for learning** - Students can experiment without cost concerns

## Notes for Students

- The server uses FastAPI, a modern Python web framework
- CORS is enabled to allow requests from your Angular app
- The `response_format` parameter ensures the LLM returns valid JSON
- Error handling is included to catch and report issues
- The code is intentionally simple and well-commented for learning
- Groq uses the Llama 3.1 70B model which is powerful and fast

