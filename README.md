# 🎬 VideoTube

A full-stack video sharing platform inspired by YouTube, built with the MERN stack. Users can upload videos, like/dislike, comment, subscribe to channels, create playlists, and track their watch history.

[![Live Demo](https://img.shields.io/badge/Live_Demo-Vercel-black?style=for-the-badge&logo=vercel&logoColor=white)](https://videotube-frontend-rust.vercel.app)
[![Backend API](https://img.shields.io/badge/Backend_API-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)](https://videotube-backend-6bas.onrender.com)

---

## 🚀 Live Demo

🔗 **Frontend:** [videotube-frontend-rust.vercel.app](https://videotube-frontend-rust.vercel.app)  
🔗 **Backend API:** [videotube-backend-6bas.onrender.com](https://videotube-backend-6bas.onrender.com)

> ⚠️ Note: Backend is hosted on Render's free tier — the first request may take 30-50 seconds to wake up the server.

---

## ✨ Features

- 🔐 User authentication (Register, Login, Logout) with JWT & secure cookies
- 📹 Video upload, playback, and management (Cloudinary integration)
- 👍 Like / 👎 Dislike videos
- 💬 Add, view, and delete comments
- 📺 Subscribe / Unsubscribe to channels
- 📋 Create, edit, delete playlists and add/remove videos
- 🕘 Watch history tracking
- ❤️ Liked videos page
- 🔍 Search videos
- 👤 Channel profile pages with subscriber counts
- ✏️ Edit profile (avatar, cover image, account details)
- 📱 Fully responsive UI

---

## 🛠️ Tech Stack

**Frontend**
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Redux](https://img.shields.io/badge/Redux-764ABC?style=for-the-badge&logo=redux&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)

**Backend**
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=node.js&logoColor=white)
![Express.js](https://img.shields.io/badge/Express.js-000000?style=for-the-badge&logo=express&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)

**Deployment & Tools**
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)
![Cloudinary](https://img.shields.io/badge/Cloudinary-3448C5?style=for-the-badge&logo=cloudinary&logoColor=white)

---

## 📂 Project Structure

```
VideoTube/
├── frontend/                  # React + Vite frontend
│   ├── src/
│   │   ├── api/               # Axios API calls (auth, video, comment, like, playlist)
│   │   ├── assets/
│   │   ├── components/        # Reusable UI components (Navbar, VideoCard, etc.)
│   │   ├── pages/              # Route pages (Home, VideoPlayer, Playlists, etc.)
│   │   ├── store/              # Redux store & slices
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── tailwind.config.js
│
├── src/                        # Express backend
│   ├── controllers/            # Route logic (user, video, playlist, etc.)
│   ├── db/                      # Database connection
│   ├── middleware/              # Auth, multer middleware
│   ├── models/                  # Mongoose schemas
│   ├── routes/                  # API route definitions
│   ├── utils/                   # ApiError, ApiResponse, asyncHandler, cloudinary
│   ├── app.js
│   ├── constants.js
│   └── index.js
│
├── .env
├── .gitignore
├── package.json
└── README.md
```
---

## 🤖 RAG Chatbot

An AI-powered chatbot built to answer questions about this project using **Retrieval-Augmented Generation (RAG)** — now with a live web interface.

### 🔗 Try it live

**[Chat with the VideoTube RAG Bot →](https://rag-chatbot-stp9ncsc7hk6vqh3itpvfm.streamlit.app/)**

### How it works

- Reads the project documentation (`README.md`)
- Converts it into embeddings using `all-MiniLM-L6-v2`
- Stores them in a **ChromaDB** vector store
- Uses **Groq's LLaMA 3.1** model to generate answers based on retrieved context

### Tech Stack

- 🦜 LangChain
- 🧠 HuggingFace Embeddings
- ⚡ Groq (LLaMA 3.1 8b Instant)
- 🗄️ ChromaDB
- 🎈 Streamlit (web interface)



