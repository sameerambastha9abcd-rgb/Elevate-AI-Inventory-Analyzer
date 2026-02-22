"""
Unit tests for sentiment analyzer module.
"""
import pytest
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))


class TestSentimentAnalyzerDemo:
    """Test cases for demo sentiment analyzer."""
    
    def test_demo_import(self):
        """Test that demo module can be imported."""
        from demo_sentiment_analyzer import main, simulate_sentiment_analysis
        assert callable(main)
        assert callable(simulate_sentiment_analysis)
    
    def test_simulate_sentiment_analysis(self, capsys):
        """Test sentiment analysis simulation produces output."""
        from demo_sentiment_analyzer import simulate_sentiment_analysis
        
        reviews = [
            "This book is amazing!",
            "Not satisfied with the purchase.",
            "It was okay, nothing special."
        ]
        
        simulate_sentiment_analysis(reviews)
        captured = capsys.readouterr()
        
        # Verify output contains expected elements
        assert "Review 1 Analysis" in captured.out
        assert "Review 2 Analysis" in captured.out
        assert "Review 3 Analysis" in captured.out
        assert "Sentiment:" in captured.out
        assert "Confidence Scores:" in captured.out
        assert "Key Phrases:" in captured.out


class TestConfigModule:
    """Test cases for configuration module."""
    
    def test_config_module_exists(self):
        """Test that config module can be imported."""
        # Note: We can't test error raising here because .env file exists
        # with credentials. The validation happens during module import.
        try:
            import config
            assert config.AZURE_LANGUAGE_KEY is not None
            assert config.AZURE_ENDPOINT is not None
        except ImportError:
            pytest.fail("Config module could not be imported")


class TestProjectStructure:
    """Test that all necessary project files exist."""
    
    def test_required_files_exist(self):
        """Test that all required project files are present."""
        required_files = [
            "sentiment_analyzer.py",
            "demo_sentiment_analyzer.py",
            "config.py",
            "requirements.txt",
            ".env.example",
            ".gitignore",
            "README.md",
            "README_SENTIMENT.md",
        ]
        
        # Get the project root (parent of tests directory)
        project_dir = Path(__file__).parent.parent
        
        for file_name in required_files:
            file_path = project_dir / file_name
            assert file_path.exists(), f"Missing required file: {file_name}"
    
    def test_requirements_file_not_empty(self):
        """Test that requirements.txt contains dependencies."""
        # Get the project root (parent of tests directory)
        project_dir = Path(__file__).parent.parent
        req_file = project_dir / "requirements.txt"
        content = req_file.read_text().strip()
        
        assert len(content) > 0
        assert "azure" in content.lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
