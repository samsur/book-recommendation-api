from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
import os
import json

# Load API key from environment variable
# Create a file named .env and add: GROQ_API_KEY=your_key_here
try:
    from dotenv import load_dotenv
    load_dotenv()
except:
    pass  # dotenv is optional

# Initialize FastAPI app
app = FastAPI(title="Book Recommendation API")

# Configure CORS to allow Angular frontend (no CORS errors!)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Initialize Groq client (FREE API!)
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("WARNING: GROQ_API_KEY not found in environment variables!")
client = Groq(api_key=api_key)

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
        
        # Call Groq API (FREE!)
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Fast and free model
            messages=[
                {"role": "system", "content": "You are a helpful assistant that responds with valid JSON."},
                {"role": "user", "content": message}
            ],
            response_format={"type": "json_object"},  # Force JSON response
            temperature=0.7
        )
        
        # Get the AI's response and parse it
        ai_response = response.choices[0].message.content
        result = json.loads(ai_response)
        
        # Return the book recommendations
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "LLM API is running", "status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

