# 🚀 Use Trained Models on Your Computer
## Download & Run Locally

---

## STEP 1: Download Models from Colab (2 minutes)

### Go Back to Colab Notebook

Create a **NEW CELL** and copy-paste this:

```python
from google.colab import files
import os

print("📥 Downloading trained models...\n")

# List available models
print("Files to download:\n")
model_files = [
    'models/lr_model.pkl',
    'models/svm_model.pkl', 
    'models/tfidf_vectorizer.pkl'
]

for file in model_files:
    if os.path.exists(file):
        size = os.path.getsize(file) / 1024 / 1024
        print(f"  ✓ {file} ({size:.1f} MB)")

print("\nStarting downloads...\n")

# Download each model
for file in model_files:
    if os.path.exists(file):
        print(f"Downloading {file}...")
        files.download(file)

print("\n✅ All files downloaded!")
print("📁 Check your Downloads folder")
```

Click ▶ to run. Files will download to your **Downloads** folder.

---

## STEP 2: Create Local Prediction Script (1 minute)

On your computer, create a new file:

**File name:** `sentiment_predictor.py`

**Location:** `C:\Users\Lenovo\Downloads\sentiment_predictor.py`

Copy-paste this code into it:

```python
import joblib
import os
from pathlib import Path

# ============================================================================
# SENTIMENT PREDICTOR - Use Trained Models Locally
# ============================================================================

class SentimentPredictor:
    """Use trained models to predict sentiment on any text"""
    
    def __init__(self, model_folder='C:\\Users\\Lenovo\\Downloads'):
        """
        Load trained models from your Downloads folder
        
        Args:
            model_folder: Path to folder with downloaded models
        """
        print("Loading models...")
        
        try:
            # Load the three components
            self.lr_model = joblib.load(os.path.join(model_folder, 'lr_model.pkl'))
            self.svm_model = joblib.load(os.path.join(model_folder, 'svm_model.pkl'))
            self.tfidf = joblib.load(os.path.join(model_folder, 'tfidf_vectorizer.pkl'))
            
            print("✅ Models loaded successfully!\n")
            
        except FileNotFoundError as e:
            print(f"❌ Error: Could not find model files in {model_folder}")
            print(f"Make sure these files are in that folder:")
            print(f"  - lr_model.pkl")
            print(f"  - svm_model.pkl")
            print(f"  - tfidf_vectorizer.pkl")
            raise
    
    def predict(self, text, model='logistic_regression'):
        """
        Predict sentiment of text
        
        Args:
            text: Text to analyze
            model: 'logistic_regression' or 'svm'
            
        Returns:
            Dictionary with sentiment and confidence
        """
        # Convert text to TF-IDF features
        text_vectorized = self.tfidf.transform([text])
        
        # Choose model
        if model == 'logistic_regression':
            prediction = self.lr_model.predict(text_vectorized)[0]
            probabilities = self.lr_model.predict_proba(text_vectorized)[0]
        else:
            prediction = self.svm_model.predict(text_vectorized)[0]
            probabilities = self.svm_model.predict_proba(text_vectorized)[0]
        
        # Get confidence
        confidence = max(probabilities)
        
        return {
            'text': text,
            'sentiment': prediction,
            'confidence': confidence,
            'probabilities': {
                'positive': probabilities[0] if 'positive' in self.lr_model.classes_ else 0,
                'neutral': probabilities[1] if 'neutral' in self.lr_model.classes_ else 0,
                'negative': probabilities[2] if 'negative' in self.lr_model.classes_ else 0,
            }
        }
    
    def predict_batch(self, texts, model='logistic_regression'):
        """
        Predict sentiment for multiple texts
        
        Args:
            texts: List of texts to analyze
            model: 'logistic_regression' or 'svm'
            
        Returns:
            List of sentiment predictions
        """
        results = []
        for text in texts:
            result = self.predict(text, model)
            results.append(result)
        return results
    
    def predict_from_file(self, filepath):
        """
        Predict sentiment for each line in a text file
        
        Args:
            filepath: Path to .txt file
            
        Returns:
            List of predictions
        """
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        results = self.predict_batch([line.strip() for line in lines])
        return results


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

if __name__ == "__main__":
    
    # Initialize predictor
    predictor = SentimentPredictor()
    
    print("=" * 70)
    print("🎯 SENTIMENT PREDICTION - LOCAL USAGE EXAMPLES")
    print("=" * 70)
    
    # Example 1: Single Text Prediction
    print("\n1️⃣ Single Text Prediction:\n")
    
    text = "I absolutely LOVE this airline! Best service ever! 😍"
    result = predictor.predict(text)
    
    print(f"Text: {result['text']}")
    print(f"Sentiment: {result['sentiment'].upper()}")
    print(f"Confidence: {result['confidence']:.1%}")
    
    # Example 2: Multiple Text Predictions
    print("\n\n2️⃣ Multiple Texts:\n")
    
    test_texts = [
        "This is amazing! I love it!",
        "It's okay, nothing special",
        "This is terrible, worst ever",
        "Pretty good, would recommend",
        "Absolutely horrible experience 😡"
    ]
    
    results = predictor.predict_batch(test_texts)
    
    for i, result in enumerate(results, 1):
        text = result['text'][:40] + "..." if len(result['text']) > 40 else result['text']
        sentiment = result['sentiment'].upper()
        confidence = result['confidence']
        
        print(f"{i}. [{sentiment:8}] {text:45} (Confidence: {confidence:.0%})")
    
    # Example 3: Using SVM Model
    print("\n\n3️⃣ Using SVM Model (Alternative):\n")
    
    text = "Not bad, but could be better"
    result_lr = predictor.predict(text, model='logistic_regression')
    result_svm = predictor.predict(text, model='svm')
    
    print(f"Text: {text}")
    print(f"Logistic Regression: {result_lr['sentiment'].upper()} ({result_lr['confidence']:.1%})")
    print(f"SVM:                 {result_svm['sentiment'].upper()} ({result_svm['confidence']:.1%})")
    
    # Example 4: Analyze File
    print("\n\n4️⃣ Analyze Text File (Optional):\n")
    
    # You can create a text file with multiple lines and analyze it:
    example_file = "example_texts.txt"
    
    if os.path.exists(example_file):
        print(f"Analyzing {example_file}...")
        results = predictor.predict_from_file(example_file)
        print(f"Found {len(results)} lines")
        for i, result in enumerate(results[:3], 1):
            print(f"  {i}. {result['sentiment'].upper()}")
    
    print("\n" + "=" * 70)
    print("✅ Ready to use! See examples above")
    print("=" * 70)
```

---

## STEP 3: Run the Script (1 minute)

### Open Terminal/PowerShell on Your Computer:

1. Press **Windows Key + R**
2. Type: `powershell`
3. Press Enter

### Run This Command:

```powershell
cd C:\Users\Lenovo\Downloads
python sentiment_predictor.py
```

You should see output like:
```
Loading models...
✅ Models loaded successfully!

======================================================================
🎯 SENTIMENT PREDICTION - LOCAL USAGE EXAMPLES
======================================================================

1️⃣ Single Text Prediction:

Text: I absolutely LOVE this airline! Best service ever! 😍
Sentiment: POSITIVE
Confidence: 95.3%

2️⃣ Multiple Texts:

1. [POSITIVE] This is amazing! I love it!     (Confidence: 89%)
2. [NEUTRAL ] It's okay, nothing special      (Confidence: 72%)
3. [NEGATIVE] This is terrible, worst ever    (Confidence: 94%)
4. [POSITIVE] Pretty good, would recommend    (Confidence: 87%)
5. [NEGATIVE] Absolutely horrible experien... (Confidence: 96%)
```

✅ **It works!**

---

## Use It in Your Own Code

Now you can use the sentiment predictor in any Python script:

### Example 1: Simple Prediction

```python
from sentiment_predictor import SentimentPredictor

predictor = SentimentPredictor()

result = predictor.predict("I love this product!")
print(result['sentiment'])  # Output: positive
print(result['confidence'])  # Output: 0.95 (95%)
```

### Example 2: Batch Processing

```python
predictor = SentimentPredictor()

messages = [
    "Great service!",
    "Not good",
    "It's okay"
]

results = predictor.predict_batch(messages)

for result in results:
    print(f"'{result['text']}' → {result['sentiment'].upper()}")
```

### Example 3: WhatsApp Analysis

```python
from sentiment_predictor import SentimentPredictor
import pandas as pd

predictor = SentimentPredictor()

# Read WhatsApp export (exported as .txt)
with open('whatsapp_chat.txt', 'r', encoding='utf-8') as f:
    messages = [line.strip() for line in f if line.strip()]

# Predict sentiment for each message
results = predictor.predict_batch(messages)

# Create DataFrame
df = pd.DataFrame(results)

# Save to CSV
df.to_csv('whatsapp_sentiment_analysis.csv', index=False)

# Print summary
print(df['sentiment'].value_counts())
```

---

## 🎯 What You Can Do Now

### ✅ Option A: Analyze Text
```python
from sentiment_predictor import SentimentPredictor

predictor = SentimentPredictor()

# Type any text you want
text = "This new update is fantastic! Love it!"
result = predictor.predict(text)

print(f"Sentiment: {result['sentiment']}")  # positive
print(f"Confidence: {result['confidence']:.0%}")  # 92%
```

### ✅ Option B: Analyze File
Create a file `texts_to_analyze.txt`:
```
This is great!
Not good at all
It's okay
I love this
Worst experience
```

Then run:
```python
from sentiment_predictor import SentimentPredictor

predictor = SentimentPredictor()
results = predictor.predict_from_file('texts_to_analyze.txt')

for result in results:
    print(f"{result['text']:20} → {result['sentiment']}")
```

### ✅ Option C: Batch Processing
```python
from sentiment_predictor import SentimentPredictor

predictor = SentimentPredictor()

texts = ["Good", "Bad", "Okay", "Excellent!", "Terrible"]
results = predictor.predict_batch(texts)

for r in results:
    print(r['sentiment'])
```

---

## 📁 File Locations

After downloading, you should have:

```
C:\Users\Lenovo\Downloads\
├── lr_model.pkl              ← Logistic Regression model
├── svm_model.pkl             ← SVM model
├── tfidf_vectorizer.pkl      ← TF-IDF vectorizer
└── sentiment_predictor.py    ← Your Python script
```

---

## 🐛 Troubleshooting

**Error: "No module named 'joblib'"**
```powershell
pip install joblib scikit-learn
```

**Error: "File not found"**
- Check files are in `C:\Users\Lenovo\Downloads\`
- Or change the path in the script

**Error: "Wrong number of features"**
- Make sure you're using the downloaded models (not incomplete ones)
- Re-download from Colab if needed

---

## ✨ You're All Set!

You now have:
✅ Trained models on your computer  
✅ Ready-to-use Python script  
✅ Ability to predict sentiment locally  
✅ No internet needed after setup  

### Next Steps:
1. Download models from Colab ⬆️
2. Save `sentiment_predictor.py` to Downloads folder
3. Run: `python sentiment_predictor.py`
4. Start predicting! 🚀

---

**Questions?** Check the examples above or ask me!
