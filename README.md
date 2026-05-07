# 🎵 Moodify – Emotion Based Music Player

Moodify is an AI-powered desktop music player that detects the user’s facial emotion in real time and creates a mood-based music experience.  
The application combines computer vision, emotion recognition, and an interactive music player UI to deliver personalized playlists based on the user's emotions.

Built using **Python**, **Kivy**, **OpenCV**, and **DeepFace**, the project focuses on blending AI with modern UI/UX design.

---

## ✨ Features

- Real-time facial emotion detection using webcam
- AI-powered emotion analysis with DeepFace
- Emotion-based playlist generation
- Interactive music player interface
- Play / Pause functionality
- Dynamic song progress tracking
- Manual mood selection support
- Modern animated UI built with Kivy
- Playlist screen with clickable song cards
- Personalized user greeting system
- Real-time camera feed rendering
- Face detection bounding box visualization
- Smooth screen navigation and transitions

---

## 🎭 Supported Emotions

The system currently detects and handles moods such as:

- Happy
- Sad
- Angry
- Neutral
- Surprise
- Calm
- Energetic

Each mood maps to a different playlist experience.

---

## 🛠️ Tech Stack

- Python
- Kivy
- OpenCV
- DeepFace
- KV Language (Kivy UI Design)

---

## 🏗️ System Architecture

The application consists of four main screens:

### 🔐 Login Screen
- User enters their name
- Personalized session initialization

### 📷 Emotion Detection Screen
- Webcam access
- Facial emotion analysis
- Live camera feed
- Real-time face bounding box rendering

### 🎵 Playlist Screen
- Displays mood-based playlists
- Interactive song selection
- Dynamic playlist generation

### 🎧 Music Player Screen
- Audio playback interface
- Song controls
- Playback progress slider
- Up-next recommendations

---

## 🤖 AI & Computer Vision

Moodify uses:

- OpenCV for camera processing and frame handling
- DeepFace for facial emotion recognition
- Real-time frame analysis for continuous mood detection

The detected emotion is analyzed and used to recommend a matching music experience.

---

## 🎨 UI/UX Highlights

- Dark modern aesthetic
- Purple gradient inspired interface
- Glassmorphism-inspired cards
- Interactive playlist rows
- Responsive screen transitions
- Custom icons and assets
- Real-time visual feedback

---

## 📁 Project Structure

```bash
Moodify/
│
├── assets/
├── login.kv
├── emotion.kv
├── playlist.kv
├── musicplayer.kv
├── main.py
└── README.md
```

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone <your-repo-link>
```

### 2. Install dependencies

```bash
pip install kivy opencv-python deepface
```

### 3. Run the application

```bash
python main.py
```

---

## 🔮 Future Improvements

- Spotify API integration
- Online playlist fetching
- Advanced recommendation system
- User authentication system
- Playlist saving and favorites
- Emotion history analytics
- Mobile application version
- Voice assistant integration

---

## 📚 Learning Outcomes

This project helped strengthen skills in:

- AI integration
- Computer vision
- Python application development
- Real-time processing
- UI/UX design
- Event-driven programming
- Kivy framework development

---

## 👥 Team Project

Developed as a collaborative academic project focused on combining artificial intelligence with interactive multimedia applications.

---

## 🎬 Demo

The project includes:

- Real-time emotion detection
- Interactive UI navigation
- Mood-based playlists
- Functional music player workflow
- Live webcam integration

---
