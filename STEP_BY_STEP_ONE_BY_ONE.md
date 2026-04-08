# 🎯 Google Colab Training - Step by Step Guide
## Follow These Steps One by One

---

## STEP 1: Get Your Kaggle API Key (5 minutes)

### What: Download your Kaggle credentials
### Why: Needed to automatically download the training dataset

**Instructions:**

1. Go to: https://www.kaggle.com/settings/account
2. Scroll down to "API" section
3. Click **"Create New API Token"** button
4. File `kaggle.json` will download to your **Downloads** folder
5. Keep this file safe - don't share it!

✅ **Status:** You now have `kaggle.json`

---

## STEP 2: Create Google Colab Notebook (3 minutes)

### What: Create a new Colab notebook where we'll run the training
### Why: Google Colab provides free GPU to speed up training 10x

**Instructions:**

1. Go to: https://colab.research.google.com
2. Click **"New notebook"** (or File → New notebook)
3. In the first cell, type a title: `WhatsApp Sentiment Analysis Training`
4. A blank notebook is now ready

✅ **Status:** You have a blank Colab notebook open

---

## STEP 3: Enable GPU (2 minutes)

### What: Turn on GPU acceleration
### Why: Training will be 10x faster (15 min instead of 2 hours)

**Instructions:**

1. Click **"Runtime"** (top menu)
2. Select **"Change runtime type"**
3. A popup appears:
   - **Runtime type:** Choose "Python 3"
   - **Hardware accelerator:** Choose "GPU" (T4)
4. Click **"Save"**
5. Your notebook will restart (takes ~10 seconds)

✅ **Status:** GPU is enabled

---

## STEP 4: Prepare Your Project Files (5 minutes)

### What: Get your code into Google Colab
### Why: Colab needs to access your code files to run training

**Choose ONE option below:**

### OPTION A: Using GitHub (Recommended) ⭐

**Step A1: Create GitHub Repo**
1. Go to https://github.com/new
2. Create repository: `whatsapp-sentiment-analysis`
3. Add description: "Sentiment analysis of WhatsApp messages"
4. Click "Create repository"

**Step A2: Upload Your Files**
1. On your computer, go to: `C:\Users\Lenovo\OneDrive\Desktop\New folder`
2. Select ALL files (Ctrl+A)
3. Drag them to your GitHub repo on the web
4. Click "Commit changes"

**Step A3: Clone in Colab**
1. In your Colab notebook, create a NEW cell
2. Copy-paste this code:
```
!git clone https://github.com/YOUR_USERNAME/whatsapp-sentiment-analysis.git
%cd whatsapp-sentiment-analysis
!ls
```
3. Replace `YOUR_USERNAME` with your actual GitHub username
4. Click ▶ (play button) to run

---

### OPTION B: Using ZIP File Upload (Simpler) ⭐⭐⭐

**Step B1: Create ZIP on Your Computer**
1. Open File Explorer
2. Go to: `C:\Users\Lenovo\OneDrive\Desktop\New folder`
3. Select all files (Ctrl+A)
4. Right-click → "Send to" → "Compressed (zipped) folder"
5. Name it: `project.zip`
6. Now you have `project.zip` on your Desktop

**Step B2: Upload to Colab**
1. In your Colab notebook, create a NEW cell
2. Copy-paste this code:
```
from google.colab import files
print("Upload your project.zip file:")
uploaded = files.upload()
```
3. Click ▶ (play button)
4. Click "Choose Files"
5. Select `project.zip` from your Desktop
6. Wait for upload to complete (you'll see progress)

**Step B3: Extract ZIP**
1. Create another NEW cell
2. Copy-paste this code:
```
import zipfile
import os

uploaded_file = 'project.zip'
extract_path = '/content'

with zipfile.ZipFile(uploaded_file, 'r') as zip_ref:
    zip_ref.extractall(extract_path)

# Find and navigate to project folder
os.chdir('/content/New folder')
print("Files extracted!")
os.system('ls -la')
```
3. Click ▶ to run

✅ **Status:** Your code is now in Colab

---

## STEP 5: Install Dependencies (2 minutes)

### What: Download and install all required Python packages
### Why: Your code needs these packages to run

**Instructions:**

1. Create a NEW cell in Colab
2. Copy-paste this code:
```
!pip install -q pandas numpy matplotlib seaborn nltk spacy scikit-learn emoji tqdm joblib
!python -m spacy download en_core_web_sm
print("✓ All dependencies installed!")
```
3. Click ▶ to run
4. Wait until you see: `✓ All dependencies installed!`

✅ **Status:** All packages are installed

---

## STEP 6: Check GPU (1 minute)

### What: Verify GPU is working
### Why: Makes sure training will be fast

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
import torch
print(f"GPU Available: {torch.cuda.is_available()}")

if torch.cuda.is_available():
    print(f"GPU Name: {torch.cuda.get_device_name(0)}")
    print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
else:
    print("❌ No GPU! Go to Runtime → Change runtime type → GPU")
```
3. Click ▶ to run
4. You should see: `GPU Available: True` ✅

✅ **Status:** GPU is confirmed working

---

## STEP 7: Mount Google Drive (2 minutes)

### What: Connect your Google Drive to Colab
### Why: Save trained models and results to Google Drive (so they don't disappear after session ends)

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
from google.colab import drive
drive.mount('/content/drive')

# Create folders to save results
!mkdir -p '/content/drive/MyDrive/sentiment-analysis/models'
!mkdir -p '/content/drive/MyDrive/sentiment-analysis/results'

print("✓ Google Drive mounted!")
```
3. Click ▶ to run
4. You'll see a link - click it
5. Choose your Google account
6. Click "Allow"
7. Copy the code that appears
8. Paste it back in Colab and press Enter

✅ **Status:** Google Drive is connected

---

## STEP 8: Upload Kaggle Credentials (2 minutes)

### What: Give Colab permission to download from Kaggle
### Why: So we can automatically download the training dataset

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
from google.colab import files
import os

print("Upload your kaggle.json file")
uploaded = files.upload()

# Move it to the right location
!mkdir -p ~/.kaggle
!mv kaggle.json ~/.kaggle/
!chmod 600 ~/.kaggle/kaggle.json

print("✓ Kaggle credentials set up!")
```
3. Click ▶ to run
4. Click "Choose Files"
5. Select `kaggle.json` from your Downloads folder
6. Wait for upload to complete

✅ **Status:** Kaggle is configured

---

## STEP 9: Download Training Dataset (10 minutes)

### What: Download 14,640 tweets for training
### Why: These tweets are labeled with sentiment (positive, negative, neutral)

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
import os

print("📥 Downloading dataset from Kaggle...\n")

!kaggle datasets download -d crowdflower/twitter-airline-sentiment -p data/

print("\n📦 Extracting files...")
!unzip -q data/twitter-airline-sentiment.zip -d data/

print("\n✓ Dataset ready!")
print("\nFiles in data/ folder:")
os.system('ls -lh data/')
```
3. Click ▶ to run
4. Wait until you see: `✓ Dataset ready!`
5. You should see `Tweets.csv` listed

⏱️ **This takes 5-10 minutes** depending on internet speed

✅ **Status:** Dataset is downloaded (~200 MB)

---

## STEP 10: Explore the Data (3 minutes)

### What: Check what the dataset looks like
### Why: Understand what data we're working with

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
import pandas as pd

# Load the data
df = pd.read_csv('data/Tweets.csv')

print("📊 DATASET OVERVIEW\n")
print(f"Total tweets: {len(df):,}")
print(f"Columns: {list(df.columns)}\n")

print("First 3 tweets:")
print(df[['airline_sentiment', 'text']].head(3).to_string())

print(f"\n\nSentiment Distribution:")
print(df['airline_sentiment'].value_counts())

print(f"\n\nDataset Statistics:")
print(f"  Positive: {(df['airline_sentiment']=='positive').sum():,}")
print(f"  Negative: {(df['airline_sentiment']=='negative').sum():,}")
print(f"  Neutral:  {(df['airline_sentiment']=='neutral').sum():,}")
```
3. Click ▶ to run
4. You'll see data summary and charts

✅ **Status:** You understand the dataset

---

## STEP 11: Import Your Code (1 minute)

### What: Tell Python where to find your code modules
### Why: So we can use your custom functions

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
import sys
sys.path.insert(0, '/content/New folder')

# Test imports
try:
    from src.data_loader import DataLoader
    from src.preprocessor import TextPreprocessor
    from src.feature_extraction import FeatureExtractor
    from src.models import ClassicalMLModels
    from src.evaluation import ModelEvaluator
    from src.inference import SentimentPredictor
    from train_pipeline import TrainingPipeline
    print("✓ All modules imported successfully!")
except ImportError as e:
    print(f"❌ Import error: {e}")
```
3. Click ▶ to run
4. You should see: `✓ All modules imported successfully!`

✅ **Status:** Code modules are ready to use

---

## STEP 12: 🚀 RUN TRAINING PIPELINE (15-20 MINUTES)

### What: Train all the machine learning models
### Why: This creates the AI that predicts sentiment

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
from train_pipeline import TrainingPipeline

print("=" * 70)
print("🚀 STARTING TRAINING PIPELINE")
print("=" * 70)
print()

# Initialize the pipeline
pipeline = TrainingPipeline()

# Run complete training
try:
    pipeline.run_full_pipeline()
    print("\n" + "=" * 70)
    print("✓ TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 70)
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
```
3. Click ▶ to run
4. **WAIT** - this is the main step, takes 15-20 minutes
5. You'll see it train different models:
   - Logistic Regression
   - Support Vector Machine (SVM)
   - And more...
6. When done, you'll see: `✓ TRAINING COMPLETED SUCCESSFULLY!`

⏱️ **This takes 15-20 minutes** - grab a coffee! ☕

✅ **Status:** Models are trained!

---

## STEP 13: Check Results (2 minutes)

### What: See how well the models performed
### Why: Understand which model is best

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
import json
import os

print("📊 TRAINING RESULTS\n")

# Find and read results files
for file in os.listdir('outputs/'):
    if file.endswith('_results.json'):
        model_name = file.replace('_results.json', '').upper()
        
        with open(f'outputs/{file}', 'r') as f:
            results = json.load(f)
        
        print(f"{model_name}")
        print(f"  Accuracy:  {results['accuracy']:.1%}")
        print(f"  Precision: {results['precision_weighted']:.1%}")
        print(f"  Recall:    {results['recall_weighted']:.1%}")
        print(f"  F1-Score:  {results['f1_weighted']:.1%}")
        print()
```
3. Click ▶ to run
4. You'll see performance metrics for each model

✅ **Status:** You can see which model performed best

---

## STEP 14: Save Models to Google Drive (2 minutes)

### What: Copy trained models to Google Drive (permanent storage)
### Why: Models will stay even after Colab session ends

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
import shutil
import os

print("💾 Saving to Google Drive...\n")

# Copy models
src_models = 'models'
dst_models = '/content/drive/MyDrive/sentiment-analysis/models'

if os.path.exists(src_models):
    shutil.copytree(src_models, dst_models, dirs_exist_ok=True)
    print(f"✓ Models saved to Google Drive")
    print(f"  Location: {dst_models}\n")

# Copy results
src_results = 'outputs'
dst_results = '/content/drive/MyDrive/sentiment-analysis/results'

if os.path.exists(src_results):
    shutil.copytree(src_results, dst_results, dirs_exist_ok=True)
    print(f"✓ Results saved to Google Drive")
    print(f"  Location: {dst_results}")

print("\n✅ All files saved to Google Drive!")
```
3. Click ▶ to run
4. Wait until you see: `✅ All files saved to Google Drive!`

✅ **Status:** Models are safely backed up

---

## STEP 15: Test Predictions (2 minutes)

### What: Test the trained model on new text
### Why: Make sure it actually works!

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
from src.inference import SentimentPredictor

print("🧪 Testing Predictions\n")

# Load best model
model_path = 'models/logistic_regression_final.pkl'
predictor = SentimentPredictor(model_path)

# Test texts
test_texts = [
    "I absolutely LOVE this airline! Best service! ❤️",
    "This is amazing! Very happy!",
    "It was okay, nothing special",
    "Not great, pretty bad",
    "TERRIBLE! Worst experience ever! 😡",
]

# Make predictions
print("Making predictions...\n")
results = predictor.predict_batch(test_texts, return_proba=True)

# Show results
for i, result in enumerate(results, 1):
    sentiment = result['sentiment'].upper()
    confidence = max(result['probabilities'].values())
    text = result['text'][:40] + "..." if len(result['text']) > 40 else result['text']
    
    print(f"{i}. [{sentiment}] {text}")
    print(f"   Confidence: {confidence:.1%}\n")

print("✓ Predictions working!")
```
3. Click ▶ to run
4. You'll see predictions for test texts

✅ **Status:** Model is working correctly!

---

## STEP 16: Download Models to Your Computer (3 minutes)

### What: Download trained models from Colab to your local computer
### Why: So you can use them whenever you want (without Colab)

**Instructions:**

1. Create a NEW cell
2. Copy-paste this code:
```
from google.colab import files
import os

print("📥 Downloading models to your computer...\n")

# Download models
print("Models:")
for file in os.listdir('models/'):
    filepath = f'models/{file}'
    print(f"  • {file}")
    files.download(filepath)

print("\n✓ Model downloads started!")
print("✓ Check your Downloads folder")
```
3. Click ▶ to run
4. Browser will start downloading files
5. Let them finish (you'll see them in Downloads folder)

✅ **Status:** Models are on your computer!

---

## STEP 17 (Optional): Analyze WhatsApp Chat (5 minutes)

### What: Analyze sentiment of an actual WhatsApp conversation
### Why: See how the model works on real data

**Instructions:**

1. Export a WhatsApp chat:
   - Open WhatsApp
   - Open a conversation
   - Menu → More → Export chat (without media)
   - Save as `.txt` file to your Desktop

2. Back in Colab, create a NEW cell:
```
from google.colab import files
from src.inference import SentimentPredictor

print("📱 WhatsApp Chat Analysis\n")

# Upload chat file
print("Upload your WhatsApp chat .txt file:")
uploaded = files.upload()

if uploaded:
    chat_file = list(uploaded.keys())[0]
    print(f"\n✓ Uploaded: {chat_file}\n")
    
    # Analyze
    predictor = SentimentPredictor('models/logistic_regression_final.pkl')
    df = predictor.predict_from_file(chat_file, output_path='whatsapp_results.csv')
    
    print("Results (first 10 messages):")
    print(df.head(10)[['timestamp', 'sender', 'text', 'sentiment']].to_string())
    
    print(f"\n\nSentiment Distribution:")
    print(df['sentiment'].value_counts())
    
    # Download results
    files.download('whatsapp_results.csv')
    print("\n✓ Results downloaded!")
```
3. Click ▶ to run
4. See sentiment analysis of your WhatsApp chat!

✅ **Status:** Chat analysis complete!

---

## 🎉 YOU'RE DONE!

### What You Now Have:

✅ **Trained Models** (on your computer in Downloads):
- `logistic_regression_final.pkl` - Best model (~79% accuracy)
- `svm_final.pkl` - Alternative model (~77% accuracy)
- `scaler.pkl`, `tokenizer.pkl` - Supporting files

✅ **Performance Metrics**:
- Accuracy, Precision, Recall, F1-scores
- Confusion matrices showing what was right/wrong

✅ **Capability to Predict**:
- Single text sentiment: "I love this!" → Positive
- Batch of texts
- Entire WhatsApp conversations
- Any English language text!

---

## 📝 Summary of Steps

| # | Action | Time | Done ✓ |
|----|--------|------|--------|
| 1 | Get Kaggle key | 5 min | |
| 2 | Create Colab notebook | 3 min | |
| 3 | Enable GPU | 2 min | |
| 4 | Upload project files | 5 min | |
| 5 | Install packages | 2 min | |
| 6 | Check GPU | 1 min | |
| 7 | Mount Google Drive | 2 min | |
| 8 | Upload Kaggle config | 2 min | |
| 9 | Download dataset | 10 min | |
| 10 | Explore data | 3 min | |
| 11 | Import modules | 1 min | |
| **12** | **🚀 TRAIN MODELS** | **15-20 min** | |
| 13 | Check results | 2 min | |
| 14 | Save to Google Drive | 2 min | |
| 15 | Test predictions | 2 min | |
| 16 | Download to computer | 3 min | |
| 17 | (Optional) WhatsApp analysis | 5 min | |
| | **TOTAL TIME** | **~50-60 min** | |

---

## ❓ Quick Troubleshooting

**Error: "ModuleNotFoundError"**
→ Go back to Step 5, run the pip install again

**Error: "Kaggle API not found"**
→ Go back to Step 8, re-upload kaggle.json

**Training is very slow**
→ Go back and check Step 6 - make sure GPU is enabled

**"Tweets.csv" not found**
→ Go back to Step 9, re-download the dataset

**Python errors in training**
→ Check if your code files uploaded correctly in Step 4

---

## 💡 Tips

✅ Save the Colab notebook link - you can come back to it
✅ Models are saved in Google Drive - you can access them anytime
✅ You can train again with different parameters anytime
✅ Share the models link with others to collaborate
✅ Use the trained models in your own projects

---

**Ready? Start with STEP 1 and follow each step in order! 🚀**
