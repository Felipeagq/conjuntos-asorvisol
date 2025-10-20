
### 🧠 **Prompt for AI: Residential Recycling System with Streamlit and SQLAlchemy**

> **Role:** You are an expert Python developer specialized in creating interactive web apps using **Streamlit**, **SQLAlchemy**, and **SQLite**.
> Your task is to build a **complete software system for residential complexes that promotes recycling**.

---

### 🎯 **General Objective:**

Develop a web application using **Streamlit** and **SQLAlchemy (with SQLite as the database)** to register, manage, and visualize recycling activity for apartments in a residential complex.
The goal is to **encourage recycling** by granting residents a **credit balance** based on the weight of their recycled materials, which they can later use to pay their **monthly maintenance fee**.

---

### 🏗️ **Functional Requirements:**

1. **Users and Apartments**

   * Each user represents an **apartment owner or tenant**.
   * Each user has: name, apartment number, email, and current balance.
   * An administrator can access all records and statistics.

2. **Types of Recyclable Waste**

   * Waste types include, for example: plastic, glass, paper, cardboard, and metal.
   * Each waste type has a **value per kilogram**, configurable by the administrator.

3. **Weekly Recycling Registration**

   * Each week, users can log their recycling data.
   * The entry should include:

     * Date of weighing
     * Waste type
     * Weight in kilograms
   * The system automatically calculates the **total value** (`weight * value_per_kg`).
   * This value is added to the user’s **credit balance**.

4. **Administration Fee Payments**

   * Each user has a **fixed monthly administration fee** (configurable by the administrator).
   * The user can use their **credit balance** to pay all or part of their monthly fee.

5. **Reports and Dashboard**

   * The administrator can view:

     * Total recycled per waste type
     * Ranking of top recycling apartments
     * Accumulated balance per user
     * History of payments and recycling activity

6. **Streamlit Interface**

   * Login page (basic or simulated authentication).
   * User dashboard: log recycling activity and view balance.
   * Admin dashboard: manage waste values, fees, users, and reports.
   * Clean, intuitive, and responsive UI.

---

### ⚙️ **Technical Requirements:**

* **Language:** Python 3.11
* **Frontend Framework:** Streamlit
* **ORM:** SQLAlchemy
* **Database:** SQLite

**Recommended folder structure:**

```
/app
  ├── main.py
  ├── database.py
  ├── models.py
  ├── crud.py
  ├── pages/
  │     ├── admin_dashboard.py
  │     ├── user_dashboard.py
  │     └── login.py
  ├── utils.py
  └── config.py
```

**Main entities:**

* `User` (id, name, apartment_number, email, balance)
* `WasteType` (id, name, value_per_kg)
* `RecyclingRecord` (id, user_id, waste_type_id, date, weight_kg, total_value)
* `Payment` (id, user_id, date, amount, method, remaining_balance)

**Relationships:**

* `User` 1️⃣—N️⃣ `RecyclingRecord`
* `User` 1️⃣—N️⃣ `Payment`
* `WasteType` 1️⃣—N️⃣ `RecyclingRecord`

---

### 🌱 **Optional Features:**

* Bar or pie charts using Streamlit (`st.pyplot` or `plotly`) to show statistics.
* Export reports to Excel or CSV.
* Allow admin to adjust the value per kg and the monthly fee.
* Validation to prevent duplicate entries within the same week.
* Display visual notifications (`st.success`, `st.error`, etc.).

---

### 📦 **Expected Output:**

A fully functional, ready-to-run project including:

* Complete source code.
* Initialized SQLite database.
* Streamlit interface ready to launch (`streamlit run main.py`).
* Sample data (3 users, 3 waste types).
* Comments in the code explaining each part.



admin@example.com
admin123