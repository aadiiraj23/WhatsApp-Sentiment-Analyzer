# 💬 WhatsApp Sentiment Analyzer

> **Analyze WhatsApp conversations with beautiful ML-powered sentiment analysis + advanced chat analytics**

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Latest-red.svg)
![ML](https://img.shields.io/badge/ML-SVM%20%26%20LR-green.svg)

---

## 🎯 Features

### 💬 Single Text Sentiment Analysis
- Instant sentiment prediction for any text
- Confidence percentage display
- Probability distribution pie charts
- 3-class classification: **Positive**, **Neutral**, **Negative**

### 📁 Batch Processing
- **CSV Upload**: Process entire spreadsheets
- **Text Pasting**: Analyze multiple messages at once
- **Summary Statistics**: Get sentiment breakdown
- **Export Results**: Download predictions as CSV

### 📱 WhatsApp Chat Analytics
Comprehensive 4-tab analytics dashboard:

| Tab | Metrics |
|-----|---------|
| **📊 Basic Stats** | Total messages, words, duration, per-user breakdown |
| **💬 Who Talks More** | Message count, char length, double texts, late-night activity |
| **⏱️ Response Patterns** | Avg reply time, fastest/slowest response, conversation starters |
| **🕐 Time Activity** | Peak hours, most active days, hourly/daily distribution |

### 📊 Beautiful Visualizations
- Interactive Plotly charts (pie, bar, distributions)
- Color-coded sentiments (😊 Green, 😐 Gold, 😞 Red)
- Responsive mobile-friendly design
- Real-time analytics dashboard

### 📖 Example Predictions
- 8 pre-loaded examples with instant feedback
- Learn how the model works interactively

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Streamlit |
| **Visualizations** | Plotly |
| **ML Models** | Scikit-learn (SVM, Logistic Regression) |
| **Data Processing** | Pandas, NumPy |
| **Feature Extraction** | TF-IDF Vectorizer |
| **Language** | Python 3.8+ |

---

## 📊 Machine Learning Models

### Training Data
- **Dataset**: Twitter US Airline Sentiment
- **Size**: 14,640 labeled tweets
- **Classes**: 3 (Positive, Neutral, Negative)

### Model Performance
| Model | Accuracy |
|-------|----------|
| **SVM** | 80.74% |
| **Logistic Regression** | 80.53% |

**Vectorizer**: TF-IDF (5000 features, unigrams + bigrams)

---

## 📦 Installation & Setup

### Step 1: Install Dependencies
```bash
pip install streamlit pandas numpy scikit-learn joblib plotly
```

### Step 2: Download Model Files
Ensure these files are in `C:\Users\Lenovo\Downloads\`:
- `lr_model.pkl` (Logistic Regression)
- `svm_model.pkl` (SVM Model)
- `tfidf_vectorizer.pkl` (TF-IDF Vectorizer)

### Step 3: Run the App
```bash
cd "c:\Users\Lenovo\OneDrive\Desktop\New folder"
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 🚀 How to Use

### 1️⃣ Single Text Analysis
```
1. Click "💬 Single Text" tab
2. Type text in the box
3. Click "🎯 Analyze Sentiment"
4. View sentiment, confidence, and probabilities
```

### 2️⃣ Batch Processing (CSV)
```
1. Click "📁 Batch Upload" tab
2. Upload CSV with 'message' column
3. Click "Analyze CSV"
4. View results and download as CSV
```

### 3️⃣ Batch Processing (Text)
```
1. Click "📁 Batch Upload" tab
2. Paste messages (one per line)
3. Click "Analyze Text"
4. See sentiment distribution chart
```

### 4️⃣ WhatsApp Chat Analytics
**Export your chat:**
```
1. Open WhatsApp chat
2. Tap Menu → More → Export Chat
3. Select "Without Media"
4. Save as .txt file
```

**Analyze:**
```
1. Click "📱 Chat Analytics" tab
2. Upload .txt or .csv file
3. Click "📊 Analyze Chat"
4. Explore 4 detailed analytics tabs
```

### 5️⃣ View Examples
```
Click "📊 Examples" tab to see 8 pre-loaded predictions
```

---

## 📂 Project Structure

```
WhatsApp Sentiment Project/
│
├── app.py                       # Main Streamlit application
├── sentiment_predictor.py       # ML prediction engine
├── whatsapp_analytics.py        # Chat analytics (4 modules)
├── convert_whatsapp.py          # TXT to CSV converter
│
├── Models (in Downloads):
│   ├── lr_model.pkl            # Logistic Regression
│   ├── svm_model.pkl           # SVM
│   └── tfidf_vectorizer.pkl    # TF-IDF
│
└── README.md                    # This file
```

---

## 📊 Supported File Formats

### CSV Format
```csv
timestamp,sender,message
04/09/2026, 10:30,Alice,Hey how are you?
04/09/2026, 10:35,Bob,I'm doing great!
```

**Required columns:** `timestamp`, `sender`, `message`

### WhatsApp TXT Export
```
04/09/2026, 10:30 - Alice: Hey how are you?
04/09/2026, 10:35 - Bob: I'm doing great!
[04/09/2026 10:30:45] Alice: Alternative format
```

---

## 📈 Analytics Explained

### Basic Stats
- **Total Messages**: Count of all messages
- **Total Words**: Sum of all words
- **Chat Duration**: Days between first and last message
- **Avg Length**: Average words per message

### Who Talks More
- **Message Count**: Total messages per person
- **Avg Chars**: Average message character length
- **Double Texts**: Consecutive messages without reply
- **Late Night**: Messages sent 11 PM - 6 AM

### Response Patterns
- **Avg Reply Time**: Average minutes to respond
- **Fastest Reply**: Quickest response time
- **Slowest Reply**: Longest response time
- **Max Streak**: Longest consecutive days chatting
- **Longest Conv**: Most messages in one conversation

### Time Activity
- **Peak Hour**: Hour with most messages
- **Peak Day**: Day with most messages
- **Hourly Chart**: Messages distributed by hour
- **Daily Chart**: Messages distributed by day

---

## 🎨 Sentiment Colors

| Sentiment | Color | Emoji |
|-----------|-------|-------|
| **Positive** | 🟢 Green | 😊 |
| **Neutral** | 🟡 Gold | 😐 |
| **Negative** | 🔴 Red | 😞 |

---

## 🔧 Troubleshooting

### Models Not Found
```
Error: FileNotFoundError
Solution: Check C:\Users\Lenovo\Downloads\ has:
  - lr_model.pkl
  - svm_model.pkl
  - tfidf_vectorizer.pkl
```

### WhatsApp TXT Not Parsing
```
Error: Could not parse messages
Solution: Ensure timestamps match these formats:
  - 04/09/2026, 10:30 - Name: Message ✓
  - [04/09/2026 10:30:45] Name: Message ✓
  - 04-09-2026 10:30 - Name: Message ✓
```

### Negative Response Times
```
Issue: Negative minutes showing
Solution: Ensure timestamps are chronological (oldest first)
Already fixed in latest version
```

### Streamlit Not Found
```bash
pip install streamlit
```

---

## 💾 Requirements

```
streamlit>=1.0.0
pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=1.0.0
joblib>=1.1.0
plotly>=5.0.0
```

Install all:
```bash
pip install -r requirements.txt
```

---

## 💡 Tips & Best Practices

### Better Predictions
✅ Use complete sentences  
✅ Include context  
✅ Use proper punctuation  
✅ Avoid excessive slang/abbreviations  

### WhatsApp Analytics Tips
✅ Export older chats (more data = better patterns)  
✅ Check time activity for conversation patterns  
✅ Group chats reveal interesting dynamics  
✅ Double texts show who's more eager to chat  

### Data Export
✅ Download batch results as CSV  
✅ Track sentiment over time  
✅ Share with team members  
✅ Use for further analysis  

---

## 🎓 How the Model Works

### Training Flow
```
1. Load Data (14,640 tweets)
   ↓
2. Preprocess (clean, tokenize)
   ↓
3. Extract Features (TF-IDF 5000 dims)
   ↓
4. Train Models (SVM & Logistic Regression)
   ↓
5. Evaluate (80%+ accuracy)
   ↓
6. Deploy (Save models)
```

### Prediction Flow
```
User Input Text
   ↓
Convert to TF-IDF Features
   ↓
Run through SVM/LR Model
   ↓
Get Prediction & Probabilities
   ↓
Display with Confidence
```

---

## 📊 Example Output

### Single Text
```
Input: "This product is amazing!"

Output:
  Sentiment: POSITIVE (91.3%)
  Positive:  91.3%
  Neutral:    7.2%
  Negative:   1.5%
```

### Batch Analysis
```
3 messages analyzed:
  ✓ "Great!" → Positive (88%)
  ✓ "Bad day" → Negative (85%)
  ✓ "It's okay" → Neutral (76%)
```

### Chat Analytics
```
Chat: Aditya ↔ Pratyush

Total Messages: 9,795
Duration: 120 days

Aditya Raj:
  Messages: 5,472 | Chars: 18.1 | Double Texts: 2,772

Pratyush:
  Messages: 4,323 | Chars: 17.6 | Double Texts: 1,623

Response Times:
  Aditya: 1,354.8 min avg
  Pratyush: 452.2 min avg

Peak Activity: Wednesday 7:00 PM
```

---

## 🔒 Privacy & Security

✅ **All Processing Local**: Analysis happens on your computer  
✅ **No Cloud Upload**: Chat data stays private  
✅ **No Data Logging**: Nothing stored after analysis  
✅ **Completely Private**: Your conversations are yours alone  

---

## ❓ FAQ

**Q: Can I analyze WhatsApp Business chats?**  
A: Yes! Format is identical.

**Q: How accurate is sentiment analysis?**  
A: ~80% on tested data. Accuracy varies with language, slang, context.

**Q: Can I use different training data?**  
A: Yes! Train new models and replace the .pkl files.

**Q: Is the app mobile-friendly?**  
A: Yes! Streamlit automatically adapts.

**Q: Can I analyze group chats?**  
A: Yes! Analytics work for any number of participants.

**Q: How do I convert old WhatsApp exports?**  
A: Use `convert_whatsapp.py` to transform .txt → .csv

**Q: What if my WhatsApp timestamp format is different?**  
A: The parser has 8 built-in formats. If not recognized, you can manually convert to CSV.

---

## 🎉 Key Highlights

🚀 **Ready to Use**: Models pre-trained and optimized  
📊 **Beautiful Design**: Modern, intuitive UI  
⚡ **Fast Processing**: Instant predictions  
🎨 **Rich Visualizations**: Interactive Plotly charts  
📱 **Mobile Friendly**: Works on any device  
🔒 **Privacy First**: Everything stays on your computer  
✨ **No Setup Required**: Works out of the box  

---

## 📞 Support

For issues or questions:
1. **Check Troubleshooting** section above
2. **Review file formats** for CSV/TXT
3. **Test with sample data** first
4. **Verify model files** are present

---

**Made with ❤️ for WhatsApp analysis**

*Version: 1.0 | Last Updated: April 9, 2026*

---

### Quick Start Command
```bash
cd "c:\Users\Lenovo\OneDrive\Desktop\New folder" && streamlit run app.py
```

🎯 **Now running:** WhatsApp Sentiment Analyzer with Chat Analytics  
📊 **Features:** 5 interactive tabs + beautiful visualizations  
⚡ **Status:** Production ready  
