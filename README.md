# Pitch Visualizer – From Words to Storyboard

## Overview
Pitch Visualizer is a Python web application that converts a narrative text into a visual storyboard.  
It automatically breaks a story into scenes, enhances each scene into a visual prompt, and generates storyboard panels displayed on a web interface.

The project demonstrates automated storytelling, prompt engineering, and dynamic UI rendering.

---

## Features

- Accepts narrative text input
- Automatically segments the story into scenes
- Enhances scenes into descriptive prompts
- Generates visual storyboard panels
- Displays scenes and visuals in sequence
- Simple web interface

---

## Tech Stack

- Python
- Flask
- NLTK (Natural Language Toolkit)
- Pillow (Image Generation)
- HTML / Jinja Templates

---

## Project Structure
pitch-visualizer/
│
├── app.py
├── image_generator.py
├── prompt_engine.py
├── text_segmenter.py
├── requirements.txt
│
├── templates/
│ └── index.html
│
└── static/
└── images/

## Installation

### 1. Clone the Repository


git clone <repository-url>
cd pitch-visualizer


### 2. Install Dependencies


pip install -r requirements.txt


### 3. Download NLTK tokenizer

Run Python and execute:


import nltk
nltk.download('punkt')


---

## Running the Application

Start the Flask server:


python app.py


Then open your browser and go to:


http://127.0.0.1:5000


---

## How It Works

1. User inputs a short narrative story.
2. The system segments the text into multiple scenes.
3. Each scene is converted into a more descriptive visual prompt.
4. An image panel is generated for each prompt.
5. The storyboard panels are displayed sequentially on the webpage.