🎬 VideoTube
A full-stack video sharing platform inspired by YouTube, built with the MERN stack. Users can upload videos, like/dislike, comment, subscribe to channels, create playlists, and track their watch history.

Live Demo Backend API

🚀 Live Demo
🔗 Frontend: videotube-frontend-rust.vercel.app
🔗 Backend API: videotube-backend-6bas.onrender.com

⚠️ Note: Backend is hosted on Render's free tier — the first request may take 30-50 seconds to wake up the server.

✨ Features
🔐 User authentication (Register, Login, Logout) with JWT & secure cookies
📹 Video upload, playback, and management (Cloudinary integration)
👍 Like / 👎 Dislike videos
💬 Add, view, and delete comments
📺 Subscribe / Unsubscribe to channels
📋 Create, edit, delete playlists and add/remove videos
🕘 Watch history tracking
❤️ Liked videos page
🔍 Search videos
👤 Channel profile pages with subscriber counts
✏️ Edit profile (avatar, cover image, account details)
📱 Fully responsive UI
🛠️ Tech Stack
Frontend React Redux Tailwind CSS Vite

Backend Node.js Express.js MongoDB JWT

Deployment & Tools Vercel Render Cloudinary

📂 Project Structure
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