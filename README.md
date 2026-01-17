# Facial Emotion Recognition System

## 📝 Project Overview

A real-time facial emotion recognition system that detects and classifies emotions from facial expressions using deep learning and computer vision. This project aims to achieve 70%+ accuracy on the FER2013 dataset with real-time performance (15+ FPS).

**Emotions Detected:** Happy, Sad, Angry, Surprise, Fear, Disgust, Neutral

## 🎯 Project Goals

- Build a CNN-based emotion recognition model
- Achieve 70%+ accuracy on FER2013 test set
- Real-time inference at 15+ FPS
- Deploy as a web application with live webcam detection
- Complete implementation in 16 weeks

## 🛠️ Technology Stack

- **Deep Learning:** TensorFlow 2.20.0 / Keras 3.13.1
- **Computer Vision:** OpenCV 4.12.0
- **Data Science:** NumPy, Pandas, Matplotlib, Seaborn
- **Machine Learning:** scikit-learn 1.8.0
- **Dataset:** FER2013 (35,887 images, 7 emotion classes)
- **Language:** Python 3.13.7

## 📂 Project Structure

```
facial-emotion-recognition/
├── data/
│   ├── raw/              # Original FER2013 dataset
│   ├── processed/        # Preprocessed data
│   └── models/           # Saved trained models
├── src/
│   ├── models/           # Model architectures (CNN, Transfer Learning)
│   ├── utils/            # Helper functions
│   └── preprocessing/    # Data augmentation and preprocessing
├── notebooks/            # Jupyter notebooks for EDA
├── tests/                # Unit tests
├── frontend/             # Web UI (HTML/CSS/JS)
├── backend/              # Flask/FastAPI server
├── logs/                 # Training logs
└── checkpoints/          # Model checkpoints
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8+ (Tested on Python 3.13.7)
- pip package manager
- Git
- Webcam (for real-time testing)

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/facial-emotion-recognition.git
cd facial-emotion-recognition
```

2. **Create virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. **Verify installation:**
```bash
python test_installation.py
```

### Download Dataset

1. Create a Kaggle account at https://www.kaggle.com
2. Download FER2013 dataset from: https://www.kaggle.com/datasets/msambare/fer2013
3. Extract to `data/raw/fer2013/`

## 📊 Dataset Information

**FER2013 Dataset:**
- **Total Images:** 35,887 grayscale images (48x48 pixels)
- **Classes:** 7 emotions
- **Split:**
  - Training: 28,709 images
  - Validation: 3,589 images
  - Test: 3,589 images
- **Source:** Kaggle (Public Domain)

**Class Distribution:**
- Happy: ~25%
- Neutral: ~20%
- Sad: ~15%
- Angry: ~12%
- Surprise: ~10%
- Fear: ~10%
- Disgust: ~8%

## 🧠 Model Architecture

### Phase 1: Custom CNN
- Convolutional layers with batch normalization
- Max pooling and dropout for regularization
- Dense layers for classification
- Target: 65%+ accuracy

### Phase 2: Transfer Learning
- Pre-trained models: VGG16, ResNet50, EfficientNet
- Fine-tuning on FER2013
- Target: 70%+ accuracy

### Phase 3: Ensemble Methods
- Combine multiple models
- Weighted averaging
- Target: 72%+ accuracy

## 📈 Training Progress

**Week 1:** Environment setup & dataset preparation ✅  
**Week 2:** Exploratory Data Analysis & preprocessing  
**Week 3-4:** Baseline CNN model  
**Week 5-6:** Transfer learning experiments  
**Week 7-8:** Model optimization & hyperparameter tuning  
**Week 9-10:** Real-time inference optimization  
**Week 11-12:** Web application development  
**Week 13-14:** Testing & deployment  
**Week 15-16:** Documentation & final evaluation  

## 🎯 Performance Metrics

- **Accuracy:** Primary metric (target: 70%+)
- **Precision, Recall, F1-Score:** Per-class evaluation
- **Confusion Matrix:** Error analysis
- **Inference Speed:** Real-time performance (target: 15+ FPS)

## 📝 Usage

### Training
```bash
# Train baseline CNN
python src/models/train_cnn.py --epochs 50 --batch_size 64

# Train with transfer learning
python src/models/train_transfer.py --model vgg16 --epochs 30
```

### Evaluation
```bash
# Evaluate on test set
python src/models/evaluate.py --model checkpoints/best_model.h5
```

### Real-time Detection
```bash
# Run webcam demo
python src/realtime_demo.py --model checkpoints/best_model.h5
```

### Web Application
```bash
# Start Flask server
python backend/app.py

# Access at http://localhost:5000
```

## 📚 References

- **FER2013 Paper:** Goodfellow et al., "Challenges in Representation Learning" (2013)
- **Key Research:** Arriaga et al., "Real-time Convolutional Neural Networks for Emotion and Gender Classification" (2017)
- **Benchmarks:** 75% accuracy achieved by Mollahosseini et al. (2016)

## 🤝 Contributing

This is a final year university project. Contributions, suggestions, and feedback are welcome!

## 📄 License

MIT License - Feel free to use this project for learning purposes.

## 👤 Author

**Your Name**  
Final Year Computer Science Project  
University Name  
2025

## 🙏 Acknowledgments

- FER2013 dataset creators
- TensorFlow and Keras teams
- OpenCV community
- Research papers and open-source implementations

---

**Status:** 🚧 In Development (Week 1 Complete)  
**Last Updated:** January 2025
