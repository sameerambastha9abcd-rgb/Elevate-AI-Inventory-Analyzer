# Azure Text Analytics - Book Review Sentiment Analysis

This project analyzes book reviews using Azure's Text Analytics service to extract sentiment and key phrases.

## Features

- **Sentiment Analysis**: Determines if a review is positive, negative, or neutral with confidence scores
- **Opinion Mining**: Analyzes opinions within the text
- **Key Phrase Extraction**: Extracts important phrases from reviews to understand what customers discuss

## Prerequisites

- Python 3.7 or higher
- Azure subscription with a Text Analytics resource
- Azure Language Key and Endpoint

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Azure Credentials

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your Azure credentials:
   ```
   AZURE_LANGUAGE_KEY=your_key_here
   AZURE_ENDPOINT=https://your_resource_name.cognitiveservices.azure.com/
   ```

### 3. Get Your Azure Credentials

1. Go to [Azure Portal](https://portal.azure.com)
2. Create a new "Language" resource (formerly Text Analytics)
3. Once created, go to Keys and Endpoint section
4. Copy one of the keys and the Endpoint URL

## Usage

Run the sentiment analysis script:

```bash
python sentiment_analyzer.py
```

## Output Example

```
--- Review 1 Analysis ---
Sentiment: positive
Confidence Scores: Positive=0.99; Neutral=0.01; Negative=0.00
Key Phrases: Java programming book, plot, easy

--- Review 2 Analysis ---
Sentiment: mixed
Confidence Scores: Positive=0.42; Neutral=0.33; Negative=0.25
Key Phrases: shipping, cover, content

--- Review 3 Analysis ---
Sentiment: negative
Confidence Scores: Positive=0.01; Neutral=0.05; Negative=0.94
Key Phrases: ending, novel, sense
```

## Project Structure

```
.
├── sentiment_analyzer.py   # Main analysis script
├── config.py               # Configuration and credentials handler
├── requirements.txt        # Python dependencies
├── .env.example            # Example environment file
├── .gitignore              # Git ignore rules (excludes .env)
└── README_SENTIMENT.md     # This file
```

## Security Notes

- ⚠️ **Never commit your `.env` file** to version control
- Store credentials securely using environment variables
- Use `.env.example` as a template for sharing configuration structure

## Customization

### Adding More Reviews

Edit the `book_reviews` list in `sentiment_analyzer.py`:

```python
book_reviews = [
    "Your review text here",
    "Another review",
    # Add more reviews...
]
```

### Modifying Analysis Parameters

- Remove `show_opinion_mining=True` if you don't need opinion analysis
- Add `language="en"` parameter to specify language

## Troubleshooting

**Error: "Azure credentials not found"**
- Ensure `.env` file exists in the project root
- Verify `AZURE_LANGUAGE_KEY` and `AZURE_ENDPOINT` are set correctly

**Error: "Invalid credentials"**
- Double-check your Azure key and endpoint in `.env`
- Ensure your Text Analytics resource is active

**Error: "Service unavailable"**
- Verify your Azure subscription is active
- Check that your endpoint URL is correct

## Further Reading

- [Azure Text Analytics Documentation](https://docs.microsoft.com/en-us/azure/cognitive-services/language-service/)
- [Azure SDK for Python](https://github.com/Azure/azure-sdk-for-python)
