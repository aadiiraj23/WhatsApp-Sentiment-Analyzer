# WhatsApp Sentiment Analysis - Google Colab Notebook
# Copy each cell below into Google Colab in order

# =============================================================================
# COLAB CELL 1: Install Dependencies
# =============================================================================

"""
!pip install -q pandas numpy matplotlib seaborn nltk spacy scikit-learn emoji tqdm
!python -m spacy download en_core_web_sm
print("✓ Dependencies installed successfully!")
"""

# =============================================================================
# COLAB CELL 2: Setup and Clone Project
# =============================================================================

"""
Option A: Clone from GitHub (RECOMMENDED)
==========================================
# First, create a GitHub repo and push your code there
# Then replace YOUR_USERNAME with your actual username

!git clone https://github.com/YOUR_USERNAME/whatsapp-sentiment-analysis.git
%cd whatsapp-sentiment-analysis
!ls

Option B: Upload ZIP file
=========================
from google.colab import files
print("Upload project.zip")
uploaded = files.upload()

!unzip -q project.zip
%cd "New folder"  # or your folder name
!ls
"""

# =============================================================================
# COLAB CELL 3: Verify Project Structure
# =============================================================================

"""
import os
import sys

# Check if all required files exist
required_files = ['config.py', 'requirements.txt', 'train_pipeline.py']
required_dirs = ['src', 'data', 'models', 'outputs']

print("Checking project structure...")
for file in required_files:
    if os.path.exists(file):
        print(f"✓ {file}")
    else:
        print(f"✗ {file} - MISSING!")

for dir_name in required_dirs:
    if os.path.exists(dir_name):
        print(f"✓ {dir_name}/")
    else:
        print(f"✗ {dir_name}/ - MISSING! Creating...")
        os.makedirs(dir_name, exist_ok=True)

print("\\nProject structure ready!")
"""

# =============================================================================
# COLAB CELL 4: Import Modules and Check GPU
# =============================================================================

"""
import sys
sys.path.insert(0, '/content/whatsapp-sentiment-analysis')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Check GPU availability
import torch
print(f"GPU Available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU Device: {torch.cuda.get_device_name(0)}")
    print(f"GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
else:
    print("No GPU detected. Go to Runtime → Change runtime type → GPU")

print("\\n✓ All modules imported successfully!")
print(f"Python version: {sys.version}")
"""

# =============================================================================
# COLAB CELL 5: Mount Google Drive (To save results)
# =============================================================================

"""
from google.colab import drive
drive.mount('/content/drive')

# Create directories in Google Drive
!mkdir -p '/content/drive/My Drive/sentiment-models'
!mkdir -p '/content/drive/My Drive/sentiment-results'
!mkdir -p '/content/drive/My Drive/sentiment-data'

print("✓ Google Drive mounted!")
print("✓ Directories created in Google Drive")
print("  - /My Drive/sentiment-models")
print("  - /My Drive/sentiment-results")
print("  - /My Drive/sentiment-data")
"""

# =============================================================================
# COLAB CELL 6: Download Dataset from Kaggle (Choose ONE option)
# =============================================================================

"""
OPTION A: Using Kaggle API (Automatic)
=======================================
!pip install -q kaggle

# Upload kaggle.json
from google.colab import files
print("\\n📁 Upload your kaggle.json file from https://www.kaggle.com/settings/account")
uploaded = files.upload()

!mkdir -p ~/.kaggle
!cp kaggle.json ~/.kaggle/
!chmod 600 ~/.kaggle/kaggle.json

# Download dataset
print("\\n📥 Downloading dataset from Kaggle...")
!kaggle datasets download -d crowdflower/twitter-airline-sentiment
!unzip -q twitter-airline-sentiment.zip -d data/

print("✓ Dataset downloaded!")
!ls data/

OPTION B: Manual Download (If Kaggle doesn't work)
==================================================
# 1. Visit: https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment
# 2. Click Download
# 3. Back in Colab, upload the zip file:

from google.colab import files
print("📁 Upload twitter-airline-sentiment.zip")
uploaded = files.upload()

!unzip -q twitter-airline-sentiment.zip -d data/
print("✓ Files uploaded and extracted!")

OPTION C:Using Google Drive (If already in Drive)
================================================
# Copy dataset from Google Drive
!cp '/content/drive/My Drive/Tweets.csv' data/
print("✓ Dataset copied from Google Drive!")
"""

# =============================================================================
# COLAB CELL 7: Explore the Dataset
# =============================================================================

"""
from src.data_loader import DataLoader

print("📊 Loading and exploring dataset...\\n")

loader = DataLoader()
if loader.load_data('data/Tweets.csv'):
    # Print statistics
    loader.explore_data()
    
    # Visualize distribution
    loader.visualize_distribution(save_path='outputs/data_distribution.png')
    
    # Save EDA statistics
    stats = loader.get_statistics_summary()
    print("\\n✓ Dataset exploration complete!")
else:
    print("✗ Failed to load dataset. Check if Tweets.csv exists in data/ folder")
"""

# =============================================================================
# COLAB CELL 8: Run Complete Training Pipeline
# =============================================================================

"""
from train_pipeline import TrainingPipeline

print("🚀 Starting Training Pipeline...\\n")
print("="*70)

# Initialize pipeline
pipeline = TrainingPipeline()

# Run complete pipeline
try:
    pipeline.run_full_pipeline()
    print("\\n✓ Training completed successfully!")
except Exception as e:
    print(f"✗ Error during training: {e}")
    import traceback
    traceback.print_exc()

# Find best model
if pipeline.results:
    best_model_name = max(pipeline.results, 
                         key=lambda x: pipeline.results[x]['f1_weighted'])
    best_f1 = pipeline.results[best_model_name]['f1_weighted']
    
    print(f"\\n🏆 Best Model: {best_model_name}")
    print(f"   F1-Score (weighted): {best_f1:.4f}")
"""

# =============================================================================
# COLAB CELL 9: Save Best Model
# =============================================================================

"""
import joblib
from config import MODELS_DIR

# Save best model
best_model_name = max(pipeline.results, 
                     key=lambda x: pipeline.results[x]['f1_weighted'])

print(f"💾 Saving best model: {best_model_name}\\n")

pipeline.save_best_model(best_model_name)

# Verify saved files
import os
print("\\nSaved models:")
for file in os.listdir('models/'):
    file_path = os.path.join('models/', file)
    file_size = os.path.getsize(file_path) / 1024 / 1024
    print(f"  ✓ {file} ({file_size:.2f} MB)")

print("\\n✓ Models saved successfully!")
"""

# =============================================================================
# COLAB CELL 10: Copy Models and Results to Google Drive
# =============================================================================

"""
import shutil
import os

print("📤 Saving to Google Drive...\\n")

# Copy models
drive_models = '/content/drive/My Drive/sentiment-models'
if os.path.exists('models/'):
    shutil.copytree('models/', drive_models, dirs_exist_ok=True)
    print(f"✓ Models saved to: {drive_models}")

# Copy results/outputs
drive_results = '/content/drive/My Drive/sentiment-results'
if os.path.exists('outputs/'):
    shutil.copytree('outputs/', drive_results, dirs_exist_ok=True)
    print(f"✓ Results saved to: {drive_results}")

# Copy dataset
drive_data = '/content/drive/My Drive/sentiment-data'
if os.path.exists('data/Tweets.csv'):
    !cp data/Tweets.csv '/content/drive/My Drive/sentiment-data/'
    print(f"✓ Dataset saved to: {drive_data}")

print("\\n✅ All files saved to Google Drive!")
print("\\nYou can now download from: https://drive.google.com")
"""

# =============================================================================
# COLAB CELL 11: Test Predictions on Sample Texts
# =============================================================================

"""
from src.inference import SentimentPredictor
import pandas as pd

print("🧪 Testing predictions on sample texts...\\n")

model_path = 'models/logistic_regression_final.pkl'
predictor = SentimentPredictor(model_path)

# Test texts
test_texts = [
    "I absolutely love this product! 😍😍😍",
    "This is amazing, best purchase ever!",
    "It's okay, nothing special",
    "Not bad, could be better",
    "This is terrible and completely useless",
    "Worst experience ever ❌",
]

# Make predictions
print("Making predictions...\\n")
results = predictor.predict_batch(test_texts, return_proba=True)

# Display results in table
results_df = pd.DataFrame([
    {
        'Text': result['text'][:50] + '...' if len(result['text']) > 50 else result['text'],
        'Sentiment': result['sentiment'].upper(),
        'Confidence': f"{max(result['probabilities'].values()):.2%}"
    }
    for result in results
])

print(results_df.to_string(index=False))

print("\\n✓ Predictions complete!")
"""

# =============================================================================
# COLAB CELL 12 (Optional): Analyze WhatsApp Chat
# =============================================================================

"""
from src.inference import SentimentPredictor
from google.colab import files

print("📱 WhatsApp Chat Sentiment Analysis\\n")

# First, you need to export a WhatsApp chat as .txt file
# Then upload it here:

print("📁 Upload your WhatsApp chat export (.txt file)")
uploaded = files.upload()

# Get the filename
if uploaded:
    chat_file = list(uploaded.keys())[0]
    print(f"\\n✓ Uploaded: {chat_file}")
    
    # Analyze
    model_path = 'models/logistic_regression_final.pkl'
    predictor = SentimentPredictor(model_path)
    
    print("\\n⏳ Analyzing chat...\\n")
    df = predictor.predict_from_file(chat_file, output_path='whatsapp_analysis.csv')
    
    print("\\nResults:")
    print(df.head(10).to_string())
    
    # Statistics
    print(f"\\n📊 Sentiment Distribution:")
    print(df['sentiment'].value_counts())
    
    # Download results
    files.download('whatsapp_analysis.csv')
    print("\\n✓ Results downloaded!")
else:
    print("No file uploaded")
"""

# =============================================================================
# COLAB CELL 13: Generate Summary Report
# =============================================================================

"""
import json
import os

print("📋 Final Training Summary\\n")
print("="*70)

# Load results
all_results = {}
for file in os.listdir('outputs/'):
    if file.endswith('_results.json'):
        model_name = file.replace('_results.json', '')
        with open(f'outputs/{file}', 'r') as f:
            all_results[model_name] = json.load(f)

# Print summary
print("\\n📊 MODEL PERFORMANCE SUMMARY:\\n")

for model_name, results in all_results.items():
    print(f"{model_name.upper()}")
    print(f"  Accuracy:       {results['accuracy']:.4f}")
    print(f"  Precision:      {results['precision_weighted']:.4f}")
    print(f"  Recall:         {results['recall_weighted']:.4f}")
    print(f"  F1-Score:       {results['f1_weighted']:.4f}")
    print()

# Find best
if all_results:
    best_model = max(all_results, 
                    key=lambda x: all_results[x]['f1_weighted'])
    best_score = all_results[best_model]['f1_weighted']
    print(f"🏆 BEST MODEL: {best_model} (F1: {best_score:.4f})")

print("\\n✅ Training completed successfully!")
print("\\n📁 Files saved to Google Drive:")
print("  - /My Drive/sentiment-models/")
print("  - /My Drive/sentiment-results/")
print("  - /My Drive/sentiment-data/")
"""

# =============================================================================
# COLAB CELL 14 (Optional): Download Individual Files
# =============================================================================

"""
# Download specific files from Colab

from google.colab import files

# Download trained models
print("Downloading models...\\n")
for file in os.listdir('models/'):
    print(f"  ✓ {file}")
    files.download(f'models/{file}')

# Download results
print("\\nDownloading results...\\n")
for file in os.listdir('outputs/'):
    if file.endswith('.json') or file.endswith('.png'):
        print(f"  ✓ {file}")
        files.download(f'outputs/{file}')

print("\\n✓ Downloads complete!")
"""

# =============================================================================
# INSTRUCTIONS
# =============================================================================

"""
HOW TO USE THIS FILE:

1. Copy each COLAB CELL section into Google Colab
2. Run cells in order (top to bottom)
3. Each cell will print progress and results

CELLS TO RUN (In Order):
  ✓ Cell 1: Install dependencies
  ✓ Cell 2: Setup and clone project
  ✓ Cell 3: Verify structure
  ✓ Cell 4: Import modules
  ✓ Cell 5: Mount Google Drive
  ✓ Cell 6: Download dataset (choose ONE option)
  ✓ Cell 7: Explore dataset
  ✓ Cell 8: Run training
  ✓ Cell 9: Save models
  ✓ Cell 10: Copy to Google Drive
  ✓ Cell 11: Test predictions
  
OPTIONAL CELLS:
  ○ Cell 12: Analyze WhatsApp chat
  ○ Cell 13: Generate summary
  ○ Cell 14: Download files

TOTAL TIME: ~30-40 minutes (depending on dataset size)

TIPS:
- Enable GPU: Runtime → Change runtime type → GPU
- Use Cell menu to easily manage cells
- Click play button (▶) to run each cell
- Read error messages if something fails
"""

print(__doc__)
