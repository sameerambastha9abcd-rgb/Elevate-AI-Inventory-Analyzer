# Elevate AI Inventory Analyzer - Azure Text Analytics Module

This comprehensive project demonstrates how to use **Azure Text Analytics** to analyze book reviews with sentiment analysis and key phrase extraction.

## 📋 Project Contents

### 📁 Core Files
- **[sentiment_analyzer.py](sentiment_analyzer.py)** - Main sentiment analysis script using real Azure credentials
- **[demo_sentiment_analyzer.py](demo_sentiment_analyzer.py)** - Demo version with simulated output (no credentials needed)
- **[config.py](config.py)** - Credential management and validation
- **[requirements.txt](requirements.txt)** - Python dependencies

### 📚 Documentation
- **[README_SENTIMENT.md](README_SENTIMENT.md)** - Detailed setup and usage guide

### 🧪 Testing & Setup
- **[tests/test_sentiment_analyzer.py](tests/test_sentiment_analyzer.py)** - Unit tests
- **[setup.sh](setup.sh)** - Linux/macOS setup script
- **[setup.bat](setup.bat)** - Windows setup script
- **[make.py](make.py)** - Python task runner

### ⚙️ Configuration
- **[.env.example](.env.example)** - Environment template (copy to `.env` and fill credentials)
- **[.gitignore](.gitignore)** - Git ignore rules (protects `.env` file)
- **[pyproject.toml](pyproject.toml)** - Project metadata and build configuration

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

**Linux/macOS:**
```bash
bash setup.sh
```

**Windows:**
```cmd
setup.bat
```

### Option 2: Manual Setup

1. **Install dependencies:**
   ```bash
   python make.py install
   # or
   pip install -r requirements.txt
   ```

2. **Try the demo (no credentials needed):**
   ```bash
   python make.py demo
   # or
   python demo_sentiment_analyzer.py
   ```

3. **For real Azure integration:**
   - Copy `.env.example` to `.env`
   - Add your Azure credentials
   - Run: `python make.py run` or `python sentiment_analyzer.py`

## 🛠️ Common Commands

Using the Python task runner:
```bash
python make.py install   # Install dependencies
python make.py demo      # Run demo version
python make.py run       # Run with Azure credentials
python make.py test      # Run unit tests
python make.py clean     # Clean up cache files
python make.py help      # Show all commands
```

## 🔐 Setting Up Azure Credentials

1. Create an Azure account at [portal.azure.com](https://portal.azure.com)
2. Create a "Language" resource (Text Analytics)
3. Copy your API key and endpoint
4. Create `.env` file:
   ```bash
   cp .env.example .env
   ```
5. Edit `.env` and add:
   ```
   AZURE_LANGUAGE_KEY=your_key_here
   AZURE_ENDPOINT=https://your_resource_name.cognitiveservices.azure.com/
   ```

## 📊 What the Project Does

The sentiment analyzer:
- ✅ Analyzes sentiment (positive/negative/neutral)
- ✅ Extracts confidence scores for each sentiment
- ✅ Performs opinion mining for detailed analysis
- ✅ Extracts key phrases from reviews
- ✅ Handles multiple reviews in batch

### Example Output
```
--- Review 1 Analysis ---
Sentiment: positive
Confidence Scores: Positive=0.99; Neutral=0.01; Negative=0.00
Key Phrases: Java programming book, plot, excellent, easy to follow
```

## 📁 Project Structure

```
.
├── sentiment_analyzer.py          # Main analysis script
├── demo_sentiment_analyzer.py     # Demo with simulated output
├── config.py                      # Configuration handler
├── make.py                        # Task runner
├── requirements.txt               # Dependencies
├── .env.example                   # Credentials template
├── .env                           # Credentials (local, in .gitignore)
├── .gitignore                     # Git ignore rules
├── setup.sh                       # Linux/macOS setup
├── setup.bat                      # Windows setup
├── pyproject.toml                 # Project metadata
├── tests/
│   └── test_sentiment_analyzer.py # Unit tests
└── README_SENTIMENT.md            # Detailed documentation
```

## 🧪 Testing

Run the test suite:
```bash
python make.py test
# or
pytest tests/ -v
```

Tests verify:
- ✅ All required files exist
- ✅ Modules can be imported correctly
- ✅ Demo functionality works
- ✅ Configuration validation

## 🔧 Troubleshooting

### "Azure credentials not found"
- Ensure `.env` file exists with valid credentials
- Check that `AZURE_LANGUAGE_KEY` and `AZURE_ENDPOINT` are set

### "Module not found" error
- Run `python make.py install` to install dependencies
- Verify Python 3.7+ is installed: `python --version`

### Tests fail
- Install pytest: `pip install pytest`
- Run tests: `python make.py test`

## 📚 Learn More

- [Azure Text Analytics Docs](https://docs.microsoft.com/en-us/azure/cognitive-services/language-service/)
- [Azure SDK for Python](https://github.com/Azure/azure-sdk-for-python)
- [Sentiment Analysis Guide](https://docs.microsoft.com/en-us/azure/cognitive-services/language-service/sentiment-opinion-mining/overview)

## 🔒 Security

⚠️ **Important:**
- Never commit `.env` file to version control (it's in `.gitignore`)
- Store credentials securely in environment variables
- Use `.env.example` as a template for sharing

## 📝 License

This project is intended for learning and demonstration purposes.

## 🤝 Contributing

Feel free to extend this project with:
- Additional sentiment analysis features
- Support for multiple languages
- Integration with databases
- Web API wrapper
- More comprehensive testing

---

**Ready to get started?** Run `bash setup.sh` (Linux/macOS) or `setup.bat` (Windows) to set up the project!