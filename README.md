# AI Buddy Travel ✈️

AI Buddy Travel is an AI-powered travel planning application that generates personalized travel itineraries based on a user's destination, budget, and trip duration.

It combines Large Language Models (LLMs) with AI image generation to create informative and visually engaging travel plans.

## Features

- Generate personalized multi-day travel itineraries.
- Get daily activity and sightseeing recommendations.
- Discover local food recommendations.
- View estimated daily and total trip costs.
- Generate AI-powered destination images for each day.
- Regenerate travel images on demand.
- Input validation and error handling.

## Technology Stack

**Frontend**
- React.js
- JavaScript
- Axios
- HTML
- CSS

**Backend**
- Python
- Flask
- Flask-CORS
- REST APIs

**Generative AI**
- Mistral LLM through OpenRouter – Travel itinerary generation.
- Cloudflare Workers AI (FLUX.1 Schnell) – AI image generation.

## Architecture

```text
User Inputs
    |
    v
React Frontend
    |
    | Axios REST API
    v
Flask Backend
    |
    +----------------------+
    |                      |
    v                      v
OpenRouter              Cloudflare
Mistral LLM             Workers AI
    |                      |
    v                      v
Travel Itinerary        AI Travel Images
    |                      |
    +-----------+----------+
                |
                v
         React Frontend
                |
                v
       Personalized Travel Plan
```

## Project Structure

```text
AI-Buddy-Travel/
|
|-- backend/
|   |-- app.py
|   |-- mistral_model.py
|   |-- image_model.py
|   |-- requirements.txt
|
|-- frontend/
|   |-- public/
|   |-- src/
|   |-- package.json
|
|-- .gitignore
```

## Setup and Installation

### Prerequisites

- Python 3.10+
- Node.js and npm
- OpenRouter API key
- Cloudflare Workers AI credentials

### 1. Clone the repository

```bash
git clone https://github.com/shivani-koukuntla/AI-Buddy-Travel.git
cd AI-Buddy-Travel
```

### 2. Configure the backend

```bash
cd backend
python -m venv venv
```

Activate the environment.

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required API credentials using environment variables. Refer to the backend configuration for the exact variable names.

Start the Flask server:

```bash
python app.py
```

### 3. Configure the frontend

Open another terminal:

```bash
cd frontend
npm install
npm start
```

Open the application at:

```text
http://localhost:3000
```

## Application Workflow

1. Enter a travel destination, budget, and number of days.
2. The React frontend sends the request to the Flask backend.
3. The backend uses Mistral through OpenRouter to generate a structured travel itinerary.
4. The itinerary includes daily activities, local food recommendations, and estimated costs.
5. Users can request AI-generated images for individual travel days.
6. Cloudflare Workers AI generates images using FLUX.1 Schnell.
7. The frontend displays the itinerary and generated images.

## Future Enhancements

- Live flight and hotel price integration.
- Maps and location-based recommendations.
- Travel itinerary export.
- User accounts and saved trips.
- Improved budget optimization.

## Author

Shivani Koukuntla