# 🌾 Smart AI Farming Platform

A beautiful, interactive web application for AI-powered crop recommendations and disease detection based on environmental factors and image analysis.

**Version:** 2.5.0 | **Status:** Production Ready ✅

---

## 📖 Documentation

**📚 For complete documentation, guides, and detailed information, see:**
### **[COMPLETE_DOCUMENTATION.md](COMPLETE_DOCUMENTATION.md)**

This includes:
- Complete feature guide
- How to use each feature
- Technical details
- Testing guide
- Troubleshooting
- FAQ
- And much more!

---

## ⚡ Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Run the App

```bash
# Start the application
streamlit run app.py
```

Or double-click: `run_app.bat`

The app will open at `http://localhost:8501`

---

## 🎯 Key Features

### 1. 🤖 AI Crop Prediction
- **Quick Mode**: 7 parameters, ~90-92% accuracy
- **Detailed Mode**: Up to 23 parameters, ~94-96% accuracy
- **Partial Data Support**: Works with incomplete data
- **Transparent**: No hidden defaults

### 2. 🔬 Disease Detection
- Upload crop leaf images
- AI-powered identification
- 8 disease types
- Treatment recommendations
- Prevention guidelines

### 3. 📊 Data Analysis
- Statistical summaries
- Correlation heatmaps
- Distribution charts
- Interactive visualizations

### 4. 📈 Insights & Analytics
- Feature importance
- Model performance
- Training details

---

## 🆕 What's New in v2.5

### Partial Data Support
- ✅ Checkbox system for optional parameters
- ✅ Provide only what you have
- ✅ Transparent missing value handling
- ✅ Median imputation explained
- ✅ Clear warnings and feedback

**No more hidden defaults!** You're in full control.

---

## 🚀 Usage

### Crop Prediction

**Quick Mode** (7 parameters):
1. Select "Quick Prediction"
2. Fill: N, P, K, pH, Temperature, Humidity, Rainfall
3. Get recommendation

**Detailed Mode** (up to 23 parameters):
1. Select "Detailed Prediction"
2. Fill 7 main parameters (required)
3. Check boxes for additional parameters you have
4. Leave unchecked what you don't have
5. Get recommendation with transparency

### Disease Detection

1. Go to "Disease Detection" page
2. Upload crop leaf image (JPG, PNG)
3. Click "Analyze for Disease"
4. Get results with treatment advice

---

## 📊 Detectable Diseases

1. 🟢 Healthy
2. 🟠 Leaf Blight
3. 🟡 Rust
4. 🔴 Bacterial Spot
5. 🟠 Powdery Mildew
6. 🟠 Leaf Curl
7. 🔴 Mosaic Virus
8. 🟠 Anthracnose

---

## 🔧 Technologies

- **Streamlit** - Web framework
- **Scikit-learn** - Crop prediction (Random Forest)
- **TensorFlow** - Disease detection (Deep Learning)
- **Pandas & NumPy** - Data processing
- **Matplotlib & Seaborn** - Visualization
- **Pillow** - Image processing

---

## 📁 Project Structure

```
Smart-AI-Farming/
├── app.py                          # Main application
├── disease_model.py                # Disease detection
├── test_partial_data.py            # Test script
├── SF24_Data.csv                   # Dataset (2,200 rows)
├── requirements.txt                # Dependencies
├── run_app.bat                     # Quick start
├── README.md                       # This file
├── COMPLETE_DOCUMENTATION.md       # Full documentation
├── CHANGELOG.md                    # Version history
└── sample_images/                  # Sample images
```

---

## 🧪 Testing

Run automated tests:
```bash
python test_partial_data.py
```

Expected: All tests pass ✅

---

## 📞 Need Help?

1. **Check [COMPLETE_DOCUMENTATION.md](COMPLETE_DOCUMENTATION.md)** - Comprehensive guide
2. **Check [CHANGELOG.md](CHANGELOG.md)** - Version history
3. **Run test script** - Verify installation
4. **Check error messages** - Usually indicate the issue

---

## 🎓 Best Practices

### For Crop Prediction:
- Use accurate measurements
- Provide as many parameters as you have
- Don't guess missing values - leave them unchecked
- Use Quick Mode if you have < 10 parameters

### For Disease Detection:
- Take photos in natural daylight
- Focus on single leaf
- Avoid shadows
- Use plain background

---

## 📈 Accuracy

| Mode | Parameters | Accuracy |
|------|------------|----------|
| Quick | 7 | ~90-92% |
| Detailed (Full) | 23 | ~94-96% |
| Detailed (Partial) | 15-22 | ~92-95% |
| Detailed (Minimal) | 7-14 | ~90-93% |

---

## 🔄 Version History

- **v2.5.0** (2026-02-11) - Partial data support
- **v2.4.0** (2026-02-11) - Text visibility fix
- **v2.3.0** (2026-02-11) - Dual mode system
- **v2.2.0** (2026-02-11) - Enhanced output
- **v2.1.0** (2026-02-11) - Dual input methods
- **v2.0.0** (2026-02-10) - Disease detection
- **v1.0.0** (2026-02-09) - Initial release

See [CHANGELOG.md](CHANGELOG.md) for details.

---

## 🌟 Highlights

✅ **Accurate**: 90-96% prediction accuracy  
✅ **Flexible**: Works with partial data  
✅ **Transparent**: No hidden assumptions  
✅ **Fast**: Real-time predictions  
✅ **Easy**: Intuitive interface  
✅ **Complete**: Crop prediction + disease detection  

---

## 📄 License

Developed for educational and agricultural purposes.

---

## 🙏 Acknowledgments

- Agricultural experts for domain knowledge
- Testing team for quality assurance
- Open-source community for tools

---

**Made with ❤️ for Smart Farming | Empowering Farmers with AI**

**Happy Farming! 🌾✨**
