# 🍽️ Restaurant Billing & Management System
A complete restaurant billing solution built using Python and MySQL.

---

## 📌 Overview
This project is a **role-based Restaurant Billing and Management System** designed to streamline restaurant operations. The system provides functional dashboards for **Manager, Admin, Waiter, and Cashier**, handling billing, orders, menu/stock updates, discounts, revenue analytics, and full audit trails.

The application runs in a **console-based interactive menu**, and all user actions are securely logged into the database.

---

## ✅ Features

### 👨‍💼 Manager
- Add / View Admins  
- Add / View / Activate / Deactivate Staff  
- View audit trails (who made what change)  
- Manage discounts (Add / Update / Toggle active)  
- Generate revenue reports  
- Export billing data (CSV)  

### 🛠️ Admin
- Manage menu (Add / Update prices / Update stock / Activate / Deactivate items)  
- Manage staff (Add / Activate / Deactivate)  
- Generate basic revenue reports  
- Export billing data  

### 👨‍🍳 Waiter / 🧾 Cashier
- Take order (live stock deduction)
- Modify order (add/remove/change quantity)
- Close bill (apply active discount + loyalty discount)
- Export billing history (CSV)
- View menu & stock availability

### 🧮 Billing Features
- GST calculation per item
- Discount types supported:
  - Active Discounts (Weekend / Festive / Special / Seasonal)
  - Loyalty Discount (after 5+ visits)
- Supports payment modes: **Cash / Card / UPI**
- Order + billing history stored in database

---

## 📊 Database Summary (MySQL)

| Table Name      | Description                    |
|-----------------|--------------------------------|
| `manager`       | Stores manager accounts        |
| `admin`         | Manages menu & staff           |
| `staff`         | Waiters / Cashiers             |
| `menu`          | Items with price, GST, stock   |
| `discounts`     | Date-based discount scheduling |
| `orders`        | Order header with totals       |
| `order_items`   | Items under each order         |
| `change_logs`   | Audit logs of every change     |

**ID Format Samples**
- Manager → `Hydmanager001`
- Admin → `Hydadmin001`
- Staff → `Hyd0001`

---

## 🗂️ Tech Stack

| Component        | Technology Used   |
|------------------|-------------------|
| Backend Language | Python            |
| Database         | MySQL             |
| Reporting        | CSV Export        |
| Authentication   | Role-Based Access |

---

## 🔧 Setup Instructions

### ✅ Install Required Python Module
```bash
pip install mysql-connector-python
```

✅ Configure Database Connection
Edit db_details.py:
```python
def connect_database():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD",
        database="RestaurantBillingSystem"
    )
```
✅ Import SQL Tables
Run the provided MySQL script to create tables and insert sample data.

✅ Run Application
```bash
python main.py
```

### 🏁 Conclusion
This project delivers a complete restaurant workflow — billing, order processing,
menu & staff management, discounts, audit logs, and reports — entirely through Python and MySQL.

---

## 📬 Connect With Me

<p align="center">
  <a href="https://www.linkedin.com/in/varun-sai-kedarisetty-bb86bb23b/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Visit%20Profile-blue?style=for-the-badge&logo=linkedin" />
  </a>
</p>

---
