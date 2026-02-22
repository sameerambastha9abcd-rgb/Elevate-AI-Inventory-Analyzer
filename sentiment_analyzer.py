"""
Azure Text Analytics Sentiment Analysis Module
Analyzes sentiment and extracts key phrases from book reviews.
"""
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential
from config import AZURE_LANGUAGE_KEY, AZURE_ENDPOINT


def authenticate_client():
    """
    Authenticate and return a Text Analytics client.
    
    Returns:
        TextAnalyticsClient: Authenticated client for Azure Text Analytics service.
    """
    ta_credential = AzureKeyCredential(AZURE_LANGUAGE_KEY)
    text_analytics_client = TextAnalyticsClient(
        endpoint=AZURE_ENDPOINT, 
        credential=ta_credential
    )
    return text_analytics_client


def analyze_book_reviews(client, reviews):
    """
    Analyze sentiment and extract key phrases from book reviews.
    
    Args:
        client (TextAnalyticsClient): Azure Text Analytics client.
        reviews (list): List of review texts to analyze.
    """
    # Perform Sentiment Analysis
    result = client.analyze_sentiment(reviews, show_opinion_mining=True)
    docs = [doc for doc in result if not doc.is_error]

    for idx, doc in enumerate(docs):
        print(f"--- Review {idx + 1} Analysis ---")
        print(f"Sentiment: {doc.sentiment}")
        print(f"Confidence Scores: Positive={doc.confidence_scores.positive:.2f}; "
              f"Neutral={doc.confidence_scores.neutral:.2f}; "
              f"Negative={doc.confidence_scores.negative:.2f}")
        
        # Key Phrase Extraction to see what customers are talking about
        phrases_result = client.extract_key_phrases([reviews[idx]])[0]
        if not phrases_result.is_error:
            print(f"Key Phrases: {', '.join(phrases_result.key_phrases)}")
        print("\n")


def main():
    """Main entry point for the sentiment analysis script."""
    # Example reviews from your bookstore
    book_reviews = [
        "The plot of this Java programming book was excellent and very easy to follow.",
        "The shipping was late and the cover was slightly damaged, but the content is okay.",
        "I hated the ending of this novel; it felt rushed and made no sense."
    ]

    # Authenticate and analyze
    client = authenticate_client()
    analyze_book_reviews(client, book_reviews)


if __name__ == "__main__":
    main()
