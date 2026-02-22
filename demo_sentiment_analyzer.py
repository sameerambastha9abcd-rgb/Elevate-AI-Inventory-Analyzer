"""
Demo version of Azure Text Analytics Sentiment Analysis
Shows simulated output without requiring actual Azure credentials.
"""

def simulate_sentiment_analysis(reviews):
    """
    Simulate sentiment analysis and key phrase extraction.
    Uses predefined results that match typical Azure Text Analytics output.
    
    Args:
        reviews (list): List of review texts to analyze.
    """
    # Simulated analysis results
    results = [
        {
            "sentiment": "positive",
            "scores": {"positive": 0.99, "neutral": 0.01, "negative": 0.00},
            "phrases": ["Java programming book", "plot", "excellent", "easy to follow"]
        },
        {
            "sentiment": "mixed",
            "scores": {"positive": 0.42, "neutral": 0.33, "negative": 0.25},
            "phrases": ["shipping", "cover", "damaged", "content", "okay"]
        },
        {
            "sentiment": "negative",
            "scores": {"positive": 0.01, "neutral": 0.05, "negative": 0.94},
            "phrases": ["ending", "novel", "rushed", "no sense"]
        }
    ]

    for idx, doc in enumerate(results):
        print(f"--- Review {idx + 1} Analysis ---")
        print(f"Review Text: \"{reviews[idx]}\"")
        print(f"Sentiment: {doc['sentiment']}")
        print(f"Confidence Scores: Positive={doc['scores']['positive']:.2f}; "
              f"Neutral={doc['scores']['neutral']:.2f}; "
              f"Negative={doc['scores']['negative']:.2f}")
        print(f"Key Phrases: {', '.join(doc['phrases'])}")
        print("\n")


def main():
    """Main entry point for the demo sentiment analysis script."""
    print("=" * 60)
    print("DEMO: Azure Text Analytics - Book Review Sentiment Analysis")
    print("(Simulated output - no Azure credentials needed)")
    print("=" * 60)
    print("\n")
    
    # Example reviews from your bookstore
    book_reviews = [
        "The plot of this Java programming book was excellent and very easy to follow.",
        "The shipping was late and the cover was slightly damaged, but the content is okay.",
        "I hated the ending of this novel; it felt rushed and made no sense."
    ]

    # Simulate analysis
    simulate_sentiment_analysis(book_reviews)
    
    print("=" * 60)
    print("Demo Complete!")
    print("To use with real Azure credentials:")
    print("1. Create .env file with your Azure credentials")
    print("2. Run: python sentiment_analyzer.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
