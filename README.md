# 🧠 AI-Driven Healthcare Monitoring System

A cloud-deployed AI-powered preventive healthcare monitoring platform that analyzes wearable health vitals and predicts user health risk levels using intelligent health analysis and real-time monitoring.

The system provides:
- Live health tracking
- AI-based risk prediction
- Dynamic health insights
- Preventive recommendations
- Cloud-hosted interactive dashboard

---

# 🌐 Live Demo

🔗 https://healthcare-ai-service-272217499052.asia-south1.run.app

---

# 📸 Application Screenshots

## 🔐 Login Page

![Login Page](screenshots/login-page.png)

---

## 📊 Health Dashboard

![Dashboard](screenshots/dashboard.png)

---

# 🚀 Features

## ✅ Authentication
- User Sign Up
- User Login
- Session handling using Local Storage

## ✅ Health Monitoring
- Heart Rate Monitoring
- SpO₂ Monitoring
- Sleep Monitoring
- Step Tracking

## ✅ AI-Based Risk Prediction
- Intelligent health risk scoring
- Low / Moderate / High risk classification
- Dynamic health analysis

## ✅ AI Health Insights
- Rule-based explainable AI engine
- Preventive healthcare recommendations
- Continuous monitoring logic

## ✅ Cloud Deployment
- Dockerized application
- Google Cloud Run deployment
- Public HTTPS access

---

# 🏗️ System Architecture

```text
Wearable / Google Fit Data
            ↓
Data Preprocessing Layer
            ↓
AI Risk Prediction Engine
            ↓
Flask Backend API
            ↓
Google Cloud Run
            ↓
Interactive Healthcare Dashboard