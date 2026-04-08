"""Quick start examples for sentiment analysis"""

# Example 1: Single Sentiment Prediction
print("="*60)
print("EXAMPLE 1: Single Text Prediction")
print("="*60)

from src.inference import SentimentPredictor

# Load model (assuming model is trained)
# predictor = SentimentPredictor('models/logistic_regression_final.pkl')

# Predict
# sentiment = predictor.predict_single("This product is absolutely amazing! 😍")
# print(f"Sentiment: {sentiment}")

print("""
from src.inference import SentimentPredictor

predictor = SentimentPredictor('models/logistic_regression_final.pkl')
sentiment = predictor.predict_single("I love this! 😍")
print(sentiment)  # Output: 'positive'
""")

# Example 2: Batch Prediction
print("\n" + "="*60)
print("EXAMPLE 2: Batch Prediction")
print("="*60)

print("""
texts = [
    "This is amazing! 😍",
    "It's just okay",
    "Terrible experience ❌"
]

results = predictor.predict_batch(texts, return_proba=True)
for result in results:
    print(f"Text: {result['text']}")
    print(f"Sentiment: {result['sentiment']}")
    print(f"Confidence: {result['probabilities']}")
    print()
""")

# Example 3: Data Processing
print("="*60)
print("EXAMPLE 3: Data Loading & Exploration")
print("="*60)

print("""
from src.data_loader import DataLoader

loader = DataLoader()
loader.load_data()  # Downloads from Kaggle if not present
loader.explore_data()
loader.visualize_distribution('outputs/eda.png')
""")

# Example 4: Text Preprocessing
print("\n" + "="*60)
print("EXAMPLE 4: Text Preprocessing")
print("="*60)

print("""
from src.preprocessor import TextPreprocessor

preprocessor = TextPreprocessor(normalize_emojis=True)

text = "OMG! I luv this 😍😍😍 Check out https://example.com @user123 #amazing"
cleaned = preprocessor.preprocess(text, full_pipeline=True)
print(cleaned)
# Output: "oh my god i love this face with tears of joy"
""")

# Example 5: Feature Extraction
print("="*60)
print("EXAMPLE 5: Feature Extraction")
print("="*60)

print("""
from src.feature_extraction import FeatureExtractor

extractor = FeatureExtractor()

texts = [
    "I love this product!",
    "This is terrible",
    "It's okay"
]

# TF-IDF features
tfidf_features = extractor.tfidf_vectorization(texts)
print(f"TF-IDF shape: {tfidf_features.shape}")
# Output: TF-IDF shape: (3, 5000)
""")

# Example 6: Model Training
print("\n" + "="*60)
print("EXAMPLE 6: Model Training")
print("="*60)

print("""
from train_pipeline import TrainingPipeline

pipeline = TrainingPipeline()
pipeline.run_full_pipeline()
# This will:
# - Load data from Kaggle
# - Preprocess texts
# - Extract features
# - Split data
# - Train models
# - Evaluate and save results
""")

# Example 7: WhatsApp Chat Analysis
print("="*60)
print("EXAMPLE 7: WhatsApp Chat Analysis")
print("="*60)

print("""
from src.inference import SentimentPredictor

predictor = SentimentPredictor('models/logistic_regression_final.pkl')

# Export WhatsApp chat and save as 'chat.txt'
# Then:
df = predictor.predict_from_file('chat.txt', output_path='results.csv')
print(df.head())

# Output CSV columns:
# date, time, sender, message, sentiment, confidence
""")

# Example 8: Custom Configuration
print("\n" + "="*60)
print("EXAMPLE 8: Custom Configuration")
print("="*60)

print("""
# Edit config.py to customize:

# Data paths
DATA_DIR = Path('data/')
MODELS_DIR = Path('models/')
OUTPUTS_DIR = Path('outputs/')

# Training parameters
BATCH_SIZE = 32
EPOCHS = 10
LEARNING_RATE = 2e-5
MAX_SEQ_LENGTH = 128

# Data split ratio
TRAIN_SIZE = 0.7
VAL_SIZE = 0.15
TEST_SIZE = 0.15

# Preprocessing options
NORMALIZE_EMOJIS = True
REMOVE_URLS = True
REMOVE_MENTIONS = True
LOWERCASE = True

# Slang dictionary
SLANG_DICT = {
    'u': 'you',
    'lol': 'laughing out loud',
    'omg': 'oh my god',
    # Add more...
}
""")

print("\n" + "="*60)
print("For more details, see README.md")
print("="*60)
