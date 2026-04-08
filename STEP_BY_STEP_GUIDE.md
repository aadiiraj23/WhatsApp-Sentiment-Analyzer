"""
STEP-BY-STEP IMPLEMENTATION GUIDE
WhatsApp Sentiment Analysis on Google Colab
"""

# ============================================================================
# STEP 1: SETUP (Do this first on your local machine - 2 minutes)
# ============================================================================

"""
1.1 Create a folder for the project (DONE ✓)
    - You already have: C:\Users\Lenovo\OneDrive\Desktop\New folder

1.2 Verify all files are in place
    - Open: C:\Users\Lenovo\OneDrive\Desktop\New folder
    - Should contain:
      ✓ src/ (folder with 6 Python files)
      ✓ config.py
      ✓ requirements.txt
      ✓ README.md
      ✓ QUICK_START.md

1.3 NO installation needed locally!
    - All training will be done on Google Colab
    - Google Colab provides free GPU/TPU
"""

# ============================================================================
# STEP 2: PREPARE FOR GOOGLE COLAB (5 minutes)
# ============================================================================

"""
2.1 Open Google Colab
    - Go to: https://colab.research.google.com
    - Sign in with your Gmail account

2.2 Create new notebook
    - Click: "New notebook"
    - Rename: "WhatsApp_Sentiment_Training"
    - Save to Google Drive

2.3 Enable GPU (IMPORTANT for faster training!)
    - Menu: Runtime → Change runtime type
    - Hardware accelerator: GPU
    - Click: Save
"""

# ============================================================================
# STEP 3: COPY PROJECT FILES TO GOOGLE COLAB (10 minutes)
# ============================================================================

"""
Option A: Using GitHub (RECOMMENDED - Fastest)
================================================

3A.1 Create GitHub repository
    - Go to: https://github.com/new
    - Repository name: "whatsapp-sentiment-analysis"
    - Description: "WhatsApp Message Sentiment Analysis with ML"
    - Make it PUBLIC
    - Create repository

3A.2 Upload files to GitHub
    - Click: "uploading an existing file"
    - Drag and drop all files from: C:\Users\Lenovo\OneDrive\Desktop\New folder
    - Include:
      ✓ src/ folder (zip it first if needed)
      ✓ config.py
      ✓ requirements.txt
      ✓ README.md
    - Commit changes

3A.3 In Google Colab, add this code to first cell:
    !git clone https://github.com/YOUR_USERNAME/whatsapp-sentiment-analysis.git
    %cd whatsapp-sentiment-analysis

    (Replace YOUR_USERNAME with your GitHub username)

Option B: Upload ZIP file (Alternative)
========================================

3B.1 Zip all files
    - Select all files in: C:\Users\Lenovo\OneDrive\Desktop\New folder
    - Right-click → Send to → Compressed (zipped) folder
    - Name: project.zip

3B.2 In Google Colab first cell:
    from google.colab import files
    uploaded = files.upload()
    
    !unzip project.zip
"""

# ============================================================================
# STEP 4: GOOGLE COLAB NOTEBOOK STRUCTURE
# ============================================================================

"""
I've created: colab_training_notebook.py
This contains the complete Colab notebook you need to use.

Copy and paste the content into Google Colab, or follow steps below.
"""

# ============================================================================
# STEP 5: RUN IN GOOGLE COLAB (20 minutes) 
# ============================================================================

"""
5.1 CELL 1: Install Dependencies
    !pip install -r requirements.txt
    !python -m spacy download en_core_web_sm

5.2 CELL 2: Import and Setup
    import sys
    sys.path.insert(0, '/content/whatsapp-sentiment-analysis')
    from src.data_loader import DataLoader
    from src.preprocessor import TextPreprocessor
    from src.feature_extraction import FeatureExtractor
    from src.models import ClassicalMLModels, ModelEvaluator
    from src.inference import SentimentPredictor
    
    print("✓ All imports successful!")

5.3 CELL 3: Mount Google Drive (To save models)
    from google.colab import drive
    drive.mount('/content/drive')
    
    # Create folders in Google Drive
    !mkdir -p '/content/drive/My Drive/sentiment-models'
    !mkdir -p '/content/drive/My Drive/sentiment-results'

5.4 CELL 4: Download Dataset from Kaggle
    # Option 1: Using Kaggle API
    !pip install -q kaggle
    
    from google.colab import files
    files.upload()  # Upload kaggle.json
    
    !mkdir -p ~/.kaggle
    !cp kaggle.json ~/.kaggle/
    !chmod 600 ~/.kaggle/kaggle.json
    
    !kaggle datasets download -d crowdflower/twitter-airline-sentiment
    !unzip -q twitter-airline-sentiment.zip -d data/
    
    # Option 2: If Kaggle doesn't work, manual download
    # Download from: https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment
    # Then upload Tweets.csv to Colab and place in data/ folder

5.5 CELL 5: Explore Data
    from src.data_loader import DataLoader
    
    loader = DataLoader()
    loader.load_data()
    loader.explore_data()
    loader.visualize_distribution(save_path='data_distribution.png')

5.6 CELL 6: Run Complete Training Pipeline
    from train_pipeline import TrainingPipeline
    
    pipeline = TrainingPipeline()
    pipeline.run_full_pipeline()
    
    best_model = max(pipeline.results, 
                    key=lambda x: pipeline.results[x]['f1_weighted'])
    print(f'\\nBest model: {best_model}')
    
    pipeline.save_best_model(best_model)

5.7 CELL 7: Save Models to Google Drive
    !cp -r models/ '/content/drive/My Drive/sentiment-models/'
    !cp -r outputs/ '/content/drive/My Drive/sentiment-results/'
    
    print("✓ Models and results saved to Google Drive!")

5.8 (Optional) CELL 8: Test Predictions
    from src.inference import SentimentPredictor
    
    predictor = SentimentPredictor('models/logistic_regression_final.pkl')
    
    test_texts = [
        "I absolutely love this product! 😍",
        "It's just okay, nothing special",
        "This is terrible and completely useless ❌"
    ]
    
    results = predictor.predict_batch(test_texts, return_proba=True)
    
    for result in results:
        print(f"Text: {result['text']}")
        print(f"Sentiment: {result['sentiment']}")
        print(f"Confidence: {max(result['probabilities'].values()):.2%}\\n")
"""

# ============================================================================
# STEP 6: GET TRAINED MODELS & RESULTS (5 minutes)
# ============================================================================

"""
After training finishes:

6.1 Download from Google Drive
    - Open: https://drive.google.com
    - Navigate to: sentiment-models folder
    - Download:
      ✓ logistic_regression_final.pkl
      ✓ svm_final.pkl (if trained)
      ✓ tfidf_vectorizer.pkl
    - Save to: C:\Users\Lenovo\OneDrive\Desktop\New folder\models\

6.2 Download results
    - Navigate to: sentiment-results folder
    - Download all CSV and PNG files
    - Save to: C:\Users\Lenovo\OneDrive\Desktop\New folder\outputs\

6.3 You now have trained models ready to use!
"""

# ============================================================================
# STEP 7: USE TRAINED MODELS LOCALLY (Optional)
# ============================================================================

"""
After downloading models, use them on your local machine:

7.1 Make predictions on new text
    from src.inference import SentimentPredictor
    
    predictor = SentimentPredictor('models/logistic_regression_final.pkl')
    
    sentiment = predictor.predict_single("I love this! 😍")
    print(sentiment)  # Output: positive

7.2 Analyze WhatsApp chat
    # Export WhatsApp chat as chat.txt
    
    df = predictor.predict_from_file('chat.txt', output_path='results.csv')
    print(df.head())

7.3 Batch predictions
    texts = ["Text 1", "Text 2", "Text 3"]
    results = predictor.predict_batch(texts, return_proba=True)
"""

# ============================================================================
# STEP 8: TROUBLESHOOTING
# ============================================================================

"""
PROBLEM: Kaggle API authentication fails
SOLUTION:
  1. Go to: https://www.kaggle.com/settings/account
  2. Click: "Create New API Token"
  3. Save kaggle.json file
  4. In Colab: files.upload() and upload this file
  5. Then: !cp kaggle.json ~/.kaggle/ && chmod 600 ~/.kaggle/kaggle.json

PROBLEM: Out of memory error
SOLUTION:
  1. Go to: Runtime → Factory reset runtime
  2. Runtime → Change runtime type → GPU
  3. Try with smaller batch size in config.py

PROBLEM: Cannot import modules
SOLUTION:
  !pip install -r requirements.txt
  !python -m spacy download en_core_web_sm

PROBLEM: Files not found error
SOLUTION:
  1. Make sure you cloned from GitHub or uploaded ZIP
  2. Check current directory: !pwd
  3. List files: !ls
  4. Navigate to correct folder: %cd whatsapp-sentiment-analysis
"""

# ============================================================================
# STEP 9: COMPLETE TIMELINE
# ============================================================================

"""
Total time: ~40 minutes

  ✓ Setup (2 min)
  ├─ Create project folder
  ├─ Download all files from project
  
  ✓ Prepare Google Colab (5 min)
  ├─ Create Colab account/login
  ├─ Create new notebook
  ├─ Enable GPU
  
  ✓ Upload files (5 min)
  ├─ Create GitHub repo OR
  ├─ Upload ZIP file
  
  ✓ Run in Colab (20-25 min)
  ├─ Install dependencies (2 min)
  ├─ Import modules (1 min)
  ├─ Mount Google Drive (1 min)
  ├─ Download dataset (5 min) ← Can take time
  ├─ Explore data (2 min)
  ├─ Train models (10 min) ← WITH GPU
  ├─ Save models (1 min)
  
  ✓ Download results (5 min)
  ├─ Download from Google Drive
  ├─ Save to local project folder
"""

# ============================================================================
# STEP 10: WHAT YOU GET AT THE END
# ============================================================================

"""
After completing all steps, you'll have:

✓ Trained Models:
  - logistic_regression_final.pkl
  - svm_final.pkl
  - tfidf_vectorizer.pkl

✓ Training Results:
  - Accuracy, Precision, Recall, F1-scores
  - Confusion matrices (PNG images)
  - JSON results files
  - EDA visualizations

✓ Capability to:
  - Predict sentiment of any text
  - Analyze WhatsApp chats
  - Make batch predictions
  - Export results to CSV

✓ Code Examples:
  - from src.inference import SentimentPredictor
  - predictor = SentimentPredictor('models/logistic_regression_final.pkl')
  - sentiment = predictor.predict_single("Your text here")
"""

# ============================================================================
# QUICK REFERENCE - TL;DR
# ============================================================================

"""
FASTEST WAY (Copy-Paste):

1. Go to: https://colab.research.google.com
2. Create new notebook
3. Runtime → Change runtime type → GPU
4. Paste:
   !git clone https://github.com/YOUR_USERNAME/whatsapp-sentiment-analysis.git
   %cd whatsapp-sentiment-analysis
   !pip install -r requirements.txt
   !python -m spacy download en_core_web_sm
   
   (Get Tweets.csv from Kaggle and upload it to data/ folder)
   
   from train_pipeline import TrainingPipeline
   pipeline = TrainingPipeline()
   pipeline.run_full_pipeline()
   
   !cp -r models/ '/content/drive/My Drive/sentiment-models/'
   !cp -r outputs/ '/content/drive/My Drive/sentiment-results/'

5. Download from Google Drive
6. Done! ✓
"""

print(__doc__)
