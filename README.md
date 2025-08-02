# 🧠 Credit Approval System

A Django-based backend system to automate and streamline the credit loan approval process using customer data and loan histories.

---

## 📋 Project Description

This project provides APIs to:
- Upload and process customer and loan data via Excel files.
- Store and manage credit records in a PostgreSQL database.
- Enable decision-making for credit approvals using background tasks (Celery/RQ).
- Display status and risk level of each loan based on criteria.

---

## 🏗️ Tech Stack

- **Backend:** Django, Django REST Framework
- **Database:** PostgreSQL
- **Task Queue:** Celery or RQ (optional)
- **Containerization:** Docker, Docker Compose
- **Others:** Pandas (for Excel), openpyxl

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/credit_approval_system.git
cd credit_approval_system
