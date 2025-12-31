# Tutorial: Building a Book Recommendation API with Python and AI

## What You Will Build

In this tutorial, you will build a complete Python web API that uses artificial intelligence to generate personalized book recommendations. The API will accept a description of what kind of books a user likes and return 9 tailored recommendations with details like title, author, genre, year, description, and rating.

This project is perfect for learning how to:
- Create web APIs with Python
- Integrate AI/LLM capabilities into your applications
- Handle JSON data
- Configure CORS for frontend integration
- Structure a production-ready Python application

The best part? Everything is free and requires no credit card!

## Prerequisites

Before starting, you should have:
- Python 3.x or higher installed on your computer
- Basic understanding of Python (variables, functions, dictionaries)
- A text editor or IDE (VS Code, PyCharm, etc.)
- Internet connection to install packages and access the AI API

## Part 1: Understanding the Architecture

### What is FastAPI?

FastAPI is a modern Python framework for building web APIs. It is:
- Fast to write code with
- Fast in performance
- Easy to learn
- Includes automatic documentation

### What is Groq?

Groq is a free AI service that provides access to powerful language models like Llama. Unlike OpenAI's ChatGPT, Groq is:
- Completely free (no credit card needed)
- Very fast
- Perfect for students and learning projects

### How Our API Works

1. User sends a POST request with their book preferences
2. Our server receives the request
3. We format a prompt and send it to Groq's AI
4. The AI generates 9 book recommendations
5. We return the recommendations as JSON to the user

## Part 2: Project Setup

### Step 1: Create Your Project Directory

Open your terminal or command prompt and create a new folder for your project:

**Windows:**
```bash
mkdir book-recommendation-api
cd book-recommendation-api
```

**Mac/Linux:**
```bash
mkdir book-recommendation-api
cd book-recommendation-api
```

### Step 2: Create a Requirements File

Create a file named `requirements.txt` in your project folder with the following content:

```
fastapi
uvicorn
groq
python-dotenv
```

Let me explain what each package does:
- **fastapi**: The web framework for building our API
- **uvicorn**: The server that runs our FastAPI application
- **groq**: The client library for connecting to Groq's AI service
- **python-dotenv**: Loads environment variables from a .env file (for API keys)

### Step 3: Install Dependencies

Run this command to install all required packages:

```bash
pip install -r requirements.txt
```

This will download and install all four packages plus their dependencies.

**Note:** If you are experienced with Python, you can optionally use a virtual environment to isolate these packages. However, for simplicity in this tutorial, we will install directly. This project only uses 4 packages, so conflicts are unlikely.

## Part 3: Getting Your Free API Key

### Step 1: Sign Up for Groq

1. Visit https://console.groq.com/
2. Click "Sign Up" and create a free account
3. Verify your email address

**Note:** No credit card is required. The service is free for basic plan!

### Step 2: Generate an API Key

1. After logging in, navigate to the "API Keys" section
2. Click "Create API Key"
3. Give it a name like "Book Recommendation Project"
4. Copy the key that appears (it will look like: `gsk_...`)
5. Save it somewhere safe (you cannot see it again after closing the window)

### Step 3: Set Up Your Environment File

Create a file named `env.example` with this content:

```
# Copy this file to .env and add your actual API key
GROQ_API_KEY=your_groq_api_key_here
```

Now copy this file to create your actual `.env` file:

**Windows:**
```bash
copy env.example .env
```

**Mac/Linux:**
```bash
cp env.example .env
```

Open the `.env` file and replace `your_groq_api_key_here` with your actual Groq API key:

```
GROQ_API_KEY=gsk_your_actual_key_here
```

**Important:** Never commit your `.env` file to version control (Git). This file contains sensitive information.

## Part 4: Building the API (Step-by-Step Code Explanation)

Now we will create our main application file. Create a file named `main.py` and follow along as we build it section by section.

### Step 1: Import Required Libraries

Add the following imports at the top of `main.py`:

```python
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
import os
import json
```

**What each import does:**
- `FastAPI`: The main class for creating our API
- `HTTPException`: For returning error responses
- `CORSMiddleware`: Allows web browsers to access our API from different domains
- `Groq`: The client for connecting to Groq's AI service
- `os`: For accessing environment variables
- `json`: For working with JSON data

### Step 2: Load Environment Variables

Add this code to load your API key from the `.env` file:

```python
# Load API key from environment variable
try:
    from dotenv import load_dotenv
    load_dotenv()
except:
    pass  # dotenv is optional
```

**Explanation:**
- We try to load the `.env` file using `load_dotenv()`
- The try/except ensures the code still works even if dotenv is not installed
- This makes the variables in `.env` available via `os.getenv()`

### Step 3: Initialize the FastAPI Application

```python
# Initialize FastAPI app
app = FastAPI(title="Book Recommendation API")
```

This creates your FastAPI application instance. The `title` parameter sets the name that appears in the automatic documentation.

### Step 4: Configure CORS

CORS (Cross-Origin Resource Sharing) allows your API to be accessed from web applications running on different domains (like your Angular frontend).

```python
# Configure CORS to allow Angular frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)
```

**Explanation:**
- `allow_origins=["*"]`: Allows requests from any domain (in production, you would specify exact domains)
- `allow_methods=["*"]`: Allows all HTTP methods (GET, POST, PUT, DELETE, etc.)
- `allow_headers=["*"]`: Allows all HTTP headers

### Step 5: Initialize the Groq Client

```python
# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("WARNING: GROQ_API_KEY not found in environment variables!")
client = Groq(api_key=api_key)
```

**Explanation:**
- `os.getenv("GROQ_API_KEY")`: Retrieves the API key from environment variables
- We print a warning if the key is not found (helpful for debugging)
- We create a Groq client instance with our API key

### Step 6: Create the Main Endpoint

Now we will create the main endpoint that generates book recommendations. This is the most important part of the application.

```python
@app.post("/api/generate")
async def generate_response(request: dict):
    """
    POST endpoint that takes a book preference prompt and returns 9 book recommendations.
    
    Send: {"prompt": "I love science fiction with time travel"}
    
    Get back: {"books": [... 9 books ...]}
    """
    # Get the user's prompt
    user_prompt = request.get("prompt", "")
    
    if not user_prompt:
        raise HTTPException(status_code=400, detail="Please provide a 'prompt' in your request")
```

**Explanation:**
- `@app.post("/api/generate")`: Creates a POST endpoint at `/api/generate`
- `async def`: Defines an asynchronous function (allows handling multiple requests efficiently)
- `request: dict`: Accepts a dictionary as the request body
- We extract the `prompt` field from the request
- If no prompt is provided, we return a 400 error

### Step 7: Prepare the AI Prompt

Add this code inside the `generate_response` function:

```python
    try:
        # Example book format to show the AI
        book_example = {
            "title": "The Time Machine",
            "author": "H.G. Wells",
            "genre": "Science Fiction",
            "year": 1895,
            "description": "A classic tale of time travel to the distant future",
            "rating": 4.5
        }
        
        # Create the message to send to the AI
        message = f"""You are a book recommendation expert.

User wants: {user_prompt}

Respond with exactly 9 book recommendations in this JSON format:
{{
    "books": [
        {json.dumps(book_example, indent=8)},
        ... (9 books total)
    ]
}}

Rules:
- Exactly 9 books
- Accurate titles, authors, and years
- Brief descriptions (1-2 sentences)
- Ratings out of 5.0
- Return ONLY valid JSON
"""
```

**Explanation:**
- We create an example book structure to show the AI what format we want
- We use an f-string to construct a detailed prompt for the AI
- The prompt includes the user's preferences and explicit instructions
- We use `json.dumps()` to convert the example into JSON format

### Step 8: Call the Groq AI API

Continue inside the `try` block:

```python
        # Call Groq API
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Fast and free model
            messages=[
                {"role": "system", "content": "You are a helpful assistant that responds with valid JSON."},
                {"role": "user", "content": message}
            ],
            response_format={"type": "json_object"},  # Force JSON response
            temperature=0.7
        )
```

**Explanation:**
- `model`: We use "llama-3.3-70b-versatile" which is powerful and fast
- `messages`: A list of messages in chat format
  - System message: Sets the AI's behavior
  - User message: Contains our actual prompt
- `response_format`: Forces the AI to respond with valid JSON
- `temperature`: Controls randomness (0.7 is balanced between creative and accurate)

### Step 9: Parse and Return the Response

```python
        # Get the AI's response and parse it
        ai_response = response.choices[0].message.content
        result = json.loads(ai_response)
        
        # Return the book recommendations
        return result
```

**Explanation:**
- We extract the content from the AI's response
- We parse the JSON string into a Python dictionary using `json.loads()`
- We return the result (FastAPI automatically converts it to JSON)

### Step 10: Add Error Handling

Complete the function with error handling:

```python
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
```

**Explanation:**
- If anything goes wrong (network error, invalid JSON, etc.), we catch the exception
- We return a 500 error with details about what went wrong

### Step 11: Add a Health Check Endpoint

After the `generate_response` function, add:

```python
@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "LLM API is running", "status": "healthy"}
```

**Explanation:**
- This creates a simple GET endpoint at the root URL
- Useful for checking if the server is running
- Returns a simple JSON message

### Step 12: Add the Server Startup Code

At the bottom of `main.py`, add:

```python
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

**Explanation:**
- `if __name__ == "__main__"`: Only runs if this file is executed directly
- `uvicorn.run()`: Starts the web server
- `host="0.0.0.0"`: Makes the server accessible from any IP address
- `port=8000`: The server will run on port 8000

## Part 5: Running Your API

### Step 1: Start the Server

In your terminal, run:

```bash
python main.py
```

You should see output like:
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

Your API is now running!

### Step 2: Test the Health Check

Open your web browser and visit:
```
http://localhost:8000
```

You should see:
```json
{
  "message": "LLM API is running",
  "status": "healthy"
}
```

### Step 3: Access the Interactive Documentation

FastAPI automatically generates interactive documentation. Visit:
```
http://localhost:8000/docs
```

You will see a Swagger UI where you can:
- See all your endpoints
- Test them directly in the browser
- View request/response formats

## Part 6: Testing the Book Recommendation Endpoint

### Method 1: Using the Interactive Docs

1. Go to `http://localhost:8000/docs`
2. Click on the `POST /api/generate` endpoint
3. Click "Try it out"
4. In the request body, enter:
```json
{
  "prompt": "I love science fiction books with time travel and adventure"
}
```
5. Click "Execute"
6. Scroll down to see the response with 9 book recommendations

### Method 2: Using cURL (Command Line)

Open a new terminal window and run:

**Windows PowerShell:**
```bash
curl -X POST http://localhost:8000/api/generate -H "Content-Type: application/json" -d "{\"prompt\": \"I enjoy mystery novels with strong female protagonists\"}"
```

**Mac/Linux:**
```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "I enjoy mystery novels with strong female protagonists"}'
```

### Method 3: Using Python Requests

Create a test file named `test_api.py`:

```python
import requests
import json

# Make a request to your API
response = requests.post(
    "http://localhost:8000/api/generate",
    json={"prompt": "I love fantasy books with magic and dragons"}
)

# Print the results nicely
result = response.json()
for i, book in enumerate(result['books'], 1):
    print(f"\n{i}. {book['title']} by {book['author']} ({book['year']})")
    print(f"   Genre: {book['genre']}")
    print(f"   Rating: {book['rating']}/5.0")
    print(f"   {book['description']}")
```

Run it with:
```bash
pip install requests  # if you haven't already
python test_api.py
```

### Example Prompts to Try

Experiment with different prompts:
- "I love science fiction books with time travel and adventure"
- "Recommend me mystery novels with strong female protagonists"
- "I'm interested in historical fiction set during World War II"
- "Give me fantasy books similar to Harry Potter"
- "I want to read classic literature from the 19th century"
- "Books about artificial intelligence and technology"
- "Romantic comedies that make you laugh out loud"

## Part 7: Understanding the Data Flow

Let's trace what happens when a user requests book recommendations:

1. **User sends request**: 
   - Endpoint: `POST /api/generate`
   - Data: `{"prompt": "I love science fiction"}`

2. **FastAPI receives the request**:
   - Routes it to the `generate_response` function
   - Validates that a prompt was provided

3. **Prepare AI prompt**:
   - We create a detailed prompt with examples
   - Include the user's preferences
   - Specify the exact JSON format we want

4. **Call Groq AI**:
   - Send the prompt to Groq's API
   - Wait for the AI to generate recommendations
   - Usually takes 1-3 seconds

5. **Process response**:
   - Parse the JSON string from the AI
   - Validate it contains book data

6. **Return to user**:
   - FastAPI converts the Python dictionary to JSON
   - Sends it back with proper HTTP headers

## Part 8: Common Issues and Troubleshooting

### Issue: "GROQ_API_KEY not found"

**Solution:**
- Make sure you created the `.env` file
- Check that your API key is correct in the `.env` file
- Verify the file is in the same directory as `main.py`
- Restart the server after creating/modifying `.env`

### Issue: "Connection error" or "API request failed"

**Solution:**
- Check your internet connection
- Verify your Groq API key is valid
- Visit https://console.groq.com/ to check your account status

### Issue: "Port 8000 is already in use"

**Solution:**
- Another application is using port 8000
- Stop the other application, or change the port in `main.py`:
```python
uvicorn.run(app, host="0.0.0.0", port=8001)  # Try port 8001 instead
```

### Issue: "Module not found" errors

**Solution:**
- Run `pip install -r requirements.txt` to install the packages
- Check that you are in the correct directory
- Make sure you are using the same Python version you installed the packages with

### Issue: "Invalid JSON response"

**Solution:**
- This is rare but can happen if the AI generates malformed JSON
- The `response_format={"type": "json_object"}` parameter should prevent this
- You can add additional JSON validation in your code if needed

## Part 9: Enhancing Your API (Optional Extensions)

Once you have the basic API working, try these enhancements:

### Add Request Validation

Install pydantic models for better validation:

```python
from pydantic import BaseModel

class BookRequest(BaseModel):
    prompt: str

@app.post("/api/generate")
async def generate_response(request: BookRequest):
    user_prompt = request.prompt
    # ... rest of the code
```

### Add Response Time Logging

Track how long requests take:

```python
import time

@app.post("/api/generate")
async def generate_response(request: dict):
    start_time = time.time()
    # ... existing code ...
    duration = time.time() - start_time
    print(f"Request completed in {duration:.2f} seconds")
    return result
```

### Add Caching

Cache recommendations to avoid repeated API calls:

```python
from functools import lru_cache

@lru_cache(maxsize=100)
def get_cached_recommendations(prompt: str):
    # ... API call logic ...
    pass
```

### Add More Endpoints

Create variations like:
- `/api/generate/fiction`: Only fiction books
- `/api/generate/nonfiction`: Only non-fiction books
- `/api/generate/bestsellers`: Focus on bestsellers

## Part 10: Integrating with a Frontend

If you are building an Angular frontend (or any other web app), here is how to connect it.

### Angular Service Example

```typescript
import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

export interface Book {
  title: string;
  author: string;
  genre: string;
  year: number;
  description: string;
  rating: number;
}

export interface BookResponse {
  books: Book[];
}

@Injectable({
  providedIn: 'root'
})
export class BookService {
  private apiUrl = 'http://localhost:8000/api/generate';

  constructor(private http: HttpClient) {}

  getRecommendations(prompt: string): Observable<BookResponse> {
    return this.http.post<BookResponse>(this.apiUrl, { prompt });
  }
}
```

### Using the Service in a Component

```typescript
import { Component } from '@angular/core';
import { BookService, Book } from './book.service';

@Component({
  selector: 'app-book-recommendations',
  template: `
    <input [(ngModel)]="userPrompt" placeholder="What books do you like?">
    <button (click)="getBooks()">Get Recommendations</button>
    
    <div *ngFor="let book of books">
      <h3>{{book.title}}</h3>
      <p>by {{book.author}} ({{book.year}})</p>
      <p>{{book.description}}</p>
    </div>
  `
})
export class BookRecommendationsComponent {
  userPrompt = '';
  books: Book[] = [];

  constructor(private bookService: BookService) {}

  getBooks() {
    this.bookService.getRecommendations(this.userPrompt).subscribe({
      next: (response) => {
        this.books = response.books;
      },
      error: (error) => {
        console.error('Error fetching books:', error);
      }
    });
  }
}
```

## Part 11: Best Practices and Tips

### Security

- **Never commit `.env` files**: Add `.env` to your `.gitignore`
- **Use environment variables**: Never hardcode API keys in your code
- **Restrict CORS in production**: Change `allow_origins=["*"]` to specific domains

### Code Organization

- **Keep functions focused**: Each function should do one thing
- **Add comments**: Explain why, not what
- **Use type hints**: Makes code more readable and catches errors
- **Handle errors gracefully**: Always have try/except blocks for external API calls

### Performance

- **Use async/await**: Makes your API handle multiple requests efficiently
- **Add rate limiting**: Prevent abuse of your API
- **Consider caching**: Save repeated AI calls for the same prompts
- **Monitor response times**: Track how long requests take

### Testing

- **Write unit tests**: Test individual functions
- **Test error cases**: What happens when things go wrong?
- **Use the interactive docs**: Swagger UI is great for manual testing
- **Create integration tests**: Test the entire flow end-to-end

## Part 12: Deployment Considerations

When you are ready to deploy your API to production:

### Environment Variables

- Set up proper environment variables on your hosting platform
- Never use `.env` files in production
- Use your hosting provider's environment variable system

### Hosting Options

Free/cheap options for students:
- **Heroku**: Easy deployment, free tier available
- **Railway**: Modern platform, generous free tier
- **Render**: Simple setup, free for small projects
- **PythonAnywhere**: Specifically for Python apps

### Production Configuration

Update CORS for production:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend-domain.com"],
    allow_credentials=True,
    allow_methods=["POST", "GET"],
    allow_headers=["Content-Type"],
)
```

## Conclusion

Congratulations! You have built a complete AI-powered book recommendation API. You have learned:

- How to set up a Python web API with FastAPI
- How to integrate with AI services (Groq/LLM)
- How to structure API endpoints and handle requests
- How to work with JSON data
- How to configure CORS for frontend integration
- Best practices for API development

### Next Steps

To continue learning:
1. Add more features (user authentication, favorites, etc.)
2. Build a frontend application to consume your API
3. Deploy your API to a hosting platform
4. Explore other AI models and capabilities
5. Add a database to store recommendations
6. Implement user accounts and personalization

### Additional Resources

- FastAPI Documentation: https://fastapi.tiangolo.com/
- Groq Documentation: https://console.groq.com/docs
- Python Official Tutorial: https://docs.python.org/3/tutorial/
- REST API Design: https://restfulapi.net/

### Getting Help

If you encounter issues:
- Read the error messages carefully (they usually tell you what is wrong)
- Check the FastAPI documentation
- Look at the Groq API documentation
- Search Stack Overflow for similar issues
- Ask your instructor or classmates

Keep experimenting and building! The best way to learn is by doing.

