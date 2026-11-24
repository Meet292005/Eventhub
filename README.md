<div align="center">

# 🎟️ EventHub — Smart Event Discovery, Ticketing & Management Platform

**A full-featured, production-ready Django platform connecting event organizers and attendees with automated seat allocation, instant Razorpay payment processing, and verifiable QR ticket passes.**

[![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Razorpay](https://img.shields.io/badge/Razorpay-Payment%20Gateway-0C2340?style=for-the-badge&logo=razorpay&logoColor=2B83EA)](https://razorpay.com/)
[![Render](https://img.shields.io/badge/Render-Deployed%20Ready-46E3B7?style=for-the-badge&logo=render&logoColor=black)](https://render.com/)
[![WhiteNoise](https://img.shields.io/badge/WhiteNoise-Static%20Files-blueviolet?style=for-the-badge)](http://whitenoise.evans.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

<br/>

<img src="screenshots/00_hero_banner.jpg" alt="EventHub Hero Banner" width="100%" style="border-radius: 12px; box-shadow: 0 8px 24px rgba(0,0,0,0.15);" />

</div>

---

## 📖 Table of Contents
- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Visual Walkthrough](#-visual-walkthrough)
- [Architecture & Tech Stack](#-architecture--tech-stack)
- [Directory Structure](#-directory-structure)
- [Local Installation & Setup](#-local-installation--setup)
- [Environment Configuration](#-environment-configuration)
- [🚀 Render Deployment Guide (Go Live)](#-render-deployment-guide-go-live)
- [Razorpay Sandbox Guide](#-razorpay-sandbox-guide)
- [Contributing & License](#-contributing--license)

---

## 🌟 Project Overview

**EventHub** bridges the gap between passionate event hosts and enthusiastic attendees. It eliminates manual booking friction with an automated ticketing pipeline, real-time seat assignments, multi-tier user dashboards, and secure financial reconciliation through Razorpay.

Whether hosting tech hackathons, international music concerts, esports tournaments, or cultural meetups, EventHub delivers a seamless experience:
- **For Organizers:** Effortlessly publish events with detailed schedules, ticket tiers, venue mapping, banner visuals, and monitor ticket sales via dedicated analytics dashboards.
- **For Attendees:** Explore trending events by category, select desired tickets, complete instant checkout via UPI/Netbanking/Cards, and receive a cryptographically unique digital pass with an embedded QR code for gate entry.

---

## ✨ Key Features

### 🏢 Organizer Management Studio
- **Streamlined Event Creation:** Set event title, description, category, date, venue location, ticket prices, capacity, and upload custom promotional banners.
- **Automated Seat Inventory:** Automatic bulk generation of `Seat` records upon event creation ensures zero seat-assignment bottlenecks during checkout.
- **Real-Time Booking Ledger:** Review attendee lists, booked ticket quantities, contact emails, and gross earnings in one unified view.
- **Gate Verification Portal:** Built-in verification interface to scan attendee QR codes and authenticate tickets at venue entry.

### 💳 Secure Payments & Checkout Flow
- **Seamless Razorpay Integration:** Full integration with Razorpay Order APIs and modal checkout.
- **Multi-Method Support:** Accepts UPI, Netbanking, Credit/Debit Cards, and Wallets.
- **Fail-Safe Verification:** Server-side signature verification with automatic status confirmation and transaction reconciliation.
- **No Popup Blocker Issues:** Checkout runs in the primary browsing session without disruptive external popups.

### 🎫 Smart Digital Tickets & QR Verification
- **Instant QR Code Generation:** Dynamically generates high-resolution QR codes encoding booking ID, attendee name, and seat numbers.
- **Printable Pass & PDF Support:** Clean, branded pass layout with date, time, venue address, and seat credentials ready for printing or offline saving.

### 🛡️ Authentication, Security & Roles
- **Dual User Roles:** Role-based access control segregating regular customers from verified event organizers.
- **Rock-Solid Session Handling:** Protected views, CSRF tokens, secure cookie sessions, and clean logout routing for all HTTP methods.
- **Render-Ready Static Serving:** WhiteNoise integration for high-performance static asset caching without external storage dependencies.

---

## 📸 Visual Walkthrough

<div align="center">

### 1. Organizer Event Creation Studio
*Publish new events with automated capacity allocation, dates, categories, and banner artwork.*
<img src="screenshots/01_event_creation.png" alt="Event Creation" width="90%" style="border-radius: 8px; margin-bottom: 20px;" />

<br/>

### 2. Seamless Razorpay Payment Gateway
*Standardized checkout modal supporting Netbanking, UPI, and Cards with instant order IDs.*
<img src="screenshots/02_razorpay_gateway.png" alt="Razorpay Gateway" width="90%" style="border-radius: 8px; margin-bottom: 20px;" />

<br/>

### 3. Bank Simulation & Authorization
*Sandbox banking simulation verifying real-time payment capture.*
<img src="screenshots/03_payment_simulator.png" alt="Bank Simulator" width="90%" style="border-radius: 8px; margin-bottom: 20px;" />

<br/>

### 4. Instant Confirmation & Seat Assignment
*Immediate booking verification with automatically assigned seats and payment references.*
<img src="screenshots/04_payment_success.png" alt="Payment Success" width="90%" style="border-radius: 8px; margin-bottom: 20px;" />

<br/>

### 5. Official Digital Pass with QR Code
*Branded, printable ticket pass with scannable entry QR code and attendee details.*
<img src="screenshots/05_qr_ticket_pass.png" alt="Digital Ticket Pass" width="90%" style="border-radius: 8px; margin-bottom: 20px;" />

<br/>

### 6. Organizer Dashboard & Profile Controls
*Clean analytics dashboard and account management.*
<img src="screenshots/06_organizer_dashboard.png" alt="Organizer Dashboard" width="90%" style="border-radius: 8px; margin-bottom: 20px;" />

</div>

---

## 🛠️ Architecture & Tech Stack

| Layer | Technologies |
|---|---|
| **Backend Framework** | [Django 5.2](https://www.djangoproject.com/) |
| **Language** | [Python 3.11+](https://www.python.org/) |
| **WSGI Server** | [Gunicorn 23.0](https://gunicorn.org/) |
| **Static File Asset Engine** | [WhiteNoise 6.9](http://whitenoise.evans.io/) |
| **Database** | SQLite3 (Local Dev) / PostgreSQL (Production via `dj-database-url` & `psycopg2-binary`) |
| **Payment Gateway** | [Razorpay Python SDK](https://github.com/razorpay/razorpay-python) |
| **QR Code Engine** | `qrcode[pil]`, Pillow, ReportLab |
| **Frontend Templates** | Django Template Language (DTL), HTML5, CSS3, JavaScript |
| **Deployment Platform** | [Render](https://render.com/) (Web Service + Blueprint support) |

---

## 📁 Directory Structure

```text
Eventhub/
├── EventHub/                      # Core Django project configuration
│   ├── settings.py                # Database, WhiteNoise, Razorpay, Auth & Render configs
│   ├── urls.py                    # Root URL routing
│   ├── wsgi.py                    # WSGI application callable for Gunicorn
│   └── asgi.py                    # ASGI callable
├── user/                          # Main application (Auth, Events, Bookings, Payments)
│   ├── models.py                  # User, Event, Booking, Seat, Organizer models
│   ├── views.py                   # Business logic (event CRUD, Razorpay flow, seat allocation)
│   ├── urls.py                    # App-level endpoints
│   ├── admin.py                   # Custom Django Admin registrations
│   └── migrations/                # Database schema migrations
├── templates/                     # Application HTML templates
│   ├── home.html                  # Landing page & event exploration
│   ├── book_qr.html               # Ticket booking & Razorpay checkout
│   ├── payment_success.html       # Confirmation & receipt
│   ├── organizer_profile/         # Host studio, event creation, scanner
│   └── profile/                   # Attendee dashboard & digital ticket pass
├── screenshots/                   # High-resolution documentation images
├── staticfiles/                   # Collected static assets for WhiteNoise
├── build.sh                       # Automated build script for Render
├── render.yaml                    # Infrastructure-as-Code blueprint for Render
├── requirements.txt               # Pinned Python package dependencies
├── .env.example                   # Environment variable template
├── manage.py                      # Django management script
└── README.md                      # Project documentation
```

---

## 💻 Local Installation & Setup

Follow these steps to run EventHub locally on your machine:

### 1. Clone the Repository
```bash
git clone https://github.com/Meet292005/Eventhub.git
cd Eventhub
```

### 2. Create and Activate Virtual Environment
```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows (Command Prompt / PowerShell)
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the project root (or copy from `.env.example`):
```bash
cp .env.example .env
```
Populate `.env` with your Razorpay keys and Django settings:
```env
DJANGO_SECRET_KEY=your-local-dev-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
RAZORPAY_KEY_ID=rzp_test_R94Mg4a2B5imdI
RAZORPAY_KEY_SECRET=Mgjr1Kz5lZOJtLz51Q2Ixa3d
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

### 5. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 7. Start the Development Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser to explore the platform.

---

## ⚙️ Environment Configuration

| Variable Name | Required | Default / Example | Purpose |
|---|---|---|---|
| `DJANGO_SECRET_KEY` | **Yes (Prod)** | Auto-generated / secret string | Cryptographic signing for sessions and CSRF |
| `DEBUG` | No | `False` on Render, `True` locally | Toggles Django debug mode |
| `ALLOWED_HOSTS` | No | `localhost,127.0.0.1,.onrender.com` | Comma-separated list of valid hosts |
| `DATABASE_URL` | No | `sqlite:///db.sqlite3` | PostgreSQL connection URL (e.g., from Render Postgres) |
| `RAZORPAY_KEY_ID` | **Yes** | `rzp_test_...` | Razorpay API Key ID |
| `RAZORPAY_KEY_SECRET` | **Yes** | `Mgjr...` | Razorpay API Secret Key |
| `EMAIL_BACKEND` | No | `django.core.mail.backends.console.EmailBackend` | Prevents SMTP timeout during checkout |
| `RENDER_EXTERNAL_HOSTNAME` | Auto | Set automatically by Render | Adds the Render domain dynamically to `ALLOWED_HOSTS` |

---

## 🚀 Render Deployment Guide (Go Live)

EventHub is pre-configured for zero-friction deployment on [Render](https://render.com/).

### Method 1: One-Click Deploy via Render Blueprint (Recommended)
1. Fork or push this repository to your GitHub account: `https://github.com/Meet292005/Eventhub`.
2. Log in to [Render Dashboard](https://dashboard.render.com/).
3. Click **New +** > **Blueprint**.
4. Connect your `Eventhub` repository.
5. Render reads `render.yaml` automatically and configures the service!
6. Click **Apply**.

---

### Method 2: Manual Web Service Setup on Render

Follow these exact steps to launch your Web Service manually:

#### Step 1: Create a New Web Service
1. In Render Dashboard, click **New +** > **Web Service**.
2. Select **Build and deploy from a Git repository**.
3. Choose your repository: `https://github.com/Meet292005/Eventhub`.

#### Step 2: Configure Service Details
Fill in the deployment settings:
- **Name:** `eventhub` (or your preferred name)
- **Region:** Singapore / Frankfurt / Oregon (choose closest to your users)
- **Branch:** `master`
- **Root Directory:** *(leave blank)*
- **Runtime:** `Python 3`

#### Step 3: Set Build & Start Commands
```text
Build Command:
./build.sh

Start Command:
gunicorn EventHub.wsgi:application
```
*(Alternative Build Command if not using script):*
```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

#### Step 4: Add Environment Variables
In the **Environment Variables** section, add:
| Key | Value |
|---|---|
| `PYTHON_VERSION` | `3.11.9` |
| `DJANGO_SECRET_KEY` | *(Click "Generate" or paste a strong random string)* |
| `DEBUG` | `False` |
| `RAZORPAY_KEY_ID` | `rzp_test_R94Mg4a2B5imdI` *(or your live key)* |
| `RAZORPAY_KEY_SECRET` | `Mgjr1Kz5lZOJtLz51Q2Ixa3d` *(or your live secret)* |
| `EMAIL_BACKEND` | `django.core.mail.backends.console.EmailBackend` |

*(Optional PostgreSQL Database)*:
If using Render PostgreSQL, click **New +** > **PostgreSQL**, create a database, copy the **Internal Database URL**, and add it as:
- `DATABASE_URL`: `postgresql://...`

#### Step 5: Deploy Web Service
1. Click **Create Web Service**.
2. Render will automatically:
   - Install dependencies from `requirements.txt`
   - Run `python manage.py collectstatic --noinput` via WhiteNoise
   - Run `python manage.py migrate`
   - Boot Gunicorn on `EventHub.wsgi:application`
3. Once the build finishes, your site will be live at:
   `https://<your-service-name>.onrender.com`

---

## 💳 Razorpay Sandbox Testing Guide

For testing payments without spending real money:
1. Open any event on the live site and click **Book Tickets**.
2. Choose ticket quantity (e.g., 1 or 2) and proceed to payment.
3. In the Razorpay modal:
   - Select **Netbanking**.
   - Choose any bank (e.g., **Punjab National Bank / HDFC / ICICI**).
   - In the Demo Simulator window, click **Success**.
4. You will be redirected immediately to the **Payment Successful** page with your allocated seats and digital pass.

---

## 👥 Authors & Acknowledgments

- **Lead Developer:** Meet Rathod ([@Meet292005](https://github.com/Meet292005))
- Built with ❤️ using Django, Razorpay & WhiteNoise.

---

<div align="center">
  <sub>Built with passion for seamless event experiences.</sub>
</div>
