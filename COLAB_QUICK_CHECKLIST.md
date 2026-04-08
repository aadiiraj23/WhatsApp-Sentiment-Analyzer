# WhatsApp Sentiment Analysis - Google Colab Quick Checklist

## ✅ Pre-Flight Checklist

Before you start, make sure you have:

- [ ] Google Account (with Google Drive access)
- [ ] Kaggle Account (for dataset download)
- [ ] kaggle.json file from Kaggle (for API access)
- [ ] All project files (or ready to zip them)
- [ ] ~30-40 minutes of time
- [ ] GPU runtime enabled in Colab

---

## 🚀 QUICK START (Copy & Paste Ready)

### Step 1: Get Kaggle API Key (5 min)
1. Go to https://www.kaggle.com/settings/account
2. Click "Create New API Token"
3. File `kaggle.json` will download to your computer
4. KEEP THIS FILE SAFE - Don't share it!

### Step 2: Open Google Colab (2 min)
1. Go to https://colab.research.google.com
2. Click "New notebook"
3. Rename it to "WhatsApp Sentiment Training"

### Step 3: Set Up GPU (3 min)
1. Click on "Runtime" (top menu)
2. Select "Change runtime type"
3. Choose: **Python 3** + **GPU** (T4)
4. Click "Save"

### Step 4: Prepare Project Files (5 min)

**OPTION A: Using GitHub (Recommended)**
1. Push your project to GitHub
2. In Colab, create new code cell
3. Run this command:
   ```
   !git clone https://github.com/YOUR_USERNAME/your-repo-name.git
   %cd your-repo-name
   ```

**OPTION B: Using ZIP File**
1. ZIP all your project files
2. In Colab, run Cell 2 from colab_training_notebook.py
3. Upload your ZIP file
4. Code will auto-extract

### Step 5: Run Training (20-25 min)
1. Open file: `colab_training_notebook.py`
2. Copy each cell (Cell 1 → Cell 13)
3. Paste into Colab notebook
4. Click ▶ play button to run each cell in order
5. Wait for each cell to complete (green checkmark)

**Key cells to watch:**
- **Cell 1**: Takes ~2 min (installing packages)
- **Cell 6**: Dataset download (5-10 min depending on speed)
- **Cell 8**: Main training (15-20 min with GPU)
- **Cell 10**: Saves to Google Drive (1-2 min)

### Step 6: Download Results (5 min)
Results auto-download to your computer. You'll see files like:
- `logistic_regression_final.pkl` - trained model
- `evaluation_results.json` - performance metrics
- `confusion_matrix.png` - visualization

### Step 7: Use Locally (Immediate!)
Once models are downloaded, you can use them:

```python
from src.inference import SentimentPredictor

predictor = SentimentPredictor('models/logistic_regression_final.pkl')

# Single prediction
result = predictor.predict_single("I love this! 😍")
print(result['sentiment'])  # Output: positive

# Batch predictions
texts = ["Great!", "Not good", "It's okay"]
results = predictor.predict_batch(texts)

# Analyze WhatsApp chat
df = predictor.predict_from_file('chat.txt')
```

---

## ⏱️ Timeline (Total: ~33-40 minutes)

| Step | Action | Time |
|------|--------|------|
| 1 | Get Kaggle key | 5 min |
| 2 | Open Colab & enable GPU | 5 min |
| 3 | Upload project files | 5 min |
| 4 | **Run Cells 1-3** (Setup) | 5 min |
| 5 | **Run Cell 6** (Download data) | 10 min* |
| 6 | **Run Cell 8** (Train models) | 15 min* |
| 7 | **Run Cells 9-11** (Results) | 5 min |
| 8 | Download & use models | 5 min |
| **TOTAL** | | **~40 min** |

*Times with GPU - will be much slower without GPU!

---

## 🔧 Troubleshooting

### "ModuleNotFoundError: No module named 'X'"
**Solution:** Run Cell 1 again to reinstall dependencies
```python
!pip install -q pandas numpy matplotlib seaborn nltk spacy scikit-learn emoji
```

### "CUDA out of memory"
**Solution:** Cell 8 is using too much GPU memory
- Reduce batch size in config.py: `BATCH_SIZE = 16` (instead of 32)
- Or restart runtime: Runtime → Restart session

### "Kaggle connection error"
**Solution:** Check kaggle.json path
```python
!ls ~/.kaggle/kaggle.json  # Should exist
!head ~/.kaggle/kaggle.json  # Should have valid content
```

### "Tweets.csv not found"
**Solution:** Dataset didn't download properly
- Manually upload Tweets.csv from your computer
- Or run Kaggle download again in Cell 6

### "Model training is too slow"
**Solution:** Verify GPU is active
```python
import torch
print(torch.cuda.is_available())  # Should print True
```

---

## 📁 Project Structure (What You'll Have at End)

After training, you'll have:

```
Local Computer:
├── models/
│   ├── logistic_regression_final.pkl
│   ├── svm_final.pkl
│   ├── scaler.pkl
│   ├── tokenizer.pkl
│   └── feature_extractor.pkl
├── outputs/
│   ├── evaluation_results.json
│   ├── confusion_matrix.png
│   ├── metrics_comparison.png
│   └── training_log.txt
└── data/
    └── Tweets.csv

Google Drive (My Drive/sentiment-analysis/):
├── models/     # All trained models
├── results/    # All evaluation results
└── data/       # Backup of dataset
```

---

## 💡 Key Cells Explained

**Cell 1:** Install everything you need
```python
!pip install -q pandas numpy sklearn torch
```

**Cell 6:** Get the training data
```python
!kaggle datasets download -d crowdflower/twitter-airline-sentiment
```

**Cell 8:** Run the entire training pipeline
```python
from train_pipeline import TrainingPipeline
pipeline = TrainingPipeline()
pipeline.run_full_pipeline()  # This does everything!
```

**Cell 11:** Test your trained models
```python
predictor = SentimentPredictor('models/logistic_regression_final.pkl')
predictor.predict_batch(["I love this!", "This is bad"])
```

---

## 🎯 What You'll Learn

After running this:
- ✓ How to train ML models in the cloud
- ✓ How to preprocess messy text data
- ✓ How to evaluate model performance
- ✓ How to make predictions on new text
- ✓ How to analyze WhatsApp conversations

---

## ❓ FAQ

**Q: Do I need to code anything?**
A: No! All code is ready to copy-paste. Just run the cells in order.

**Q: What if Colab disconnects?**
A: Your models are saved to Google Drive, so run again from Cell 10.

**Q: Can I modify the cells?**
A: Yes! Change hyperparameters in config.py before Cell 8.

**Q: How long do models stay saved?**
A: In Google Drive forever (until you delete). In Colab, until session ends.

**Q: What's the best model?**
A: Usually Logistic Regression or SVM. Check Cell 9 for comparison.

---

## 📞 Support

If something breaks:
1. Check Troubleshooting section above
2. Read the error message carefully
3. Check output of previous cells
4. Check config.py has correct paths
5. Try: Runtime → Restart session

---

## ✅ Success Checklist

When you're done, you should have:
- [ ] Trained 2-4 different ML models ✓
- [ ] Performance metrics (accuracy ~75-85%) ✓
- [ ] Confusion matrices plotted ✓
- [ ] Models saved locally ✓
- [ ] Models saved in Google Drive ✓
- [ ] Test predictions working ✓
- [ ] WhatsApp analysis capability ✓

---

## 🎉 Next Steps

Once training is complete:

1. **Use locally:**
   ```python
   from src.inference import SentimentPredictor
   p = SentimentPredictor('models/logistic_regression_final.pkl')
   p.predict_single("I love this!")
   ```

2. **Analyze WhatsApp chats:**
   - Export chat as .txt
   - Run: `p.predict_from_file('chat.txt')`
   - Get CSV with sentiment scores

3. **Improve accuracy:**
   - Experiment with different models in Cell 8
   - Adjust preprocessing in config.py
   - Use BERT model for better results (+5-10% accuracy)

4. **Deploy:**
   - Load model in production
   - Use `SentimentPredictor` class
   - Can integrate with web app, bot, etc.

---

**Ready? Let's go! 🚀**

1. Download `colab_training_notebook.py`
2. Go to Google Colab
3. Start copying cells!

Good luck! 🍀
