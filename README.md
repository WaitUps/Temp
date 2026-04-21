
# **Coursera Capstone: Back-End Developer**

-----

This repository contains my final capstone project for the [Meta Back-End Developer Capstone](https://www.coursera.org/learn/back-end-developer-capstone) as part of the [Meta Back-End Developer](https://www.coursera.org/programs/back-end-developer-esxok/professional-certificates/meta-back-end-developer) Professional Certificate.

**Key Skills Demonstrated:**

  - **Full-Stack API Development:** Built a robust REST API for restaurant menu and table booking management using Django Rest Framework (DRF).
  - **Database Architecture:** Designed and implemented relational schemas in **MySQL 9.x** with complex field constraints and manual ID management.
  - **Security & Authentication:** Integrated **Djoser** and **Token-based authentication** to secure sensitive endpoints.
  - **Automated Testing:** Developed a comprehensive test suite using Django `TestCase` to validate model logic and API view responses.
  - **Professional Tooling:** Utilized **Insomnia** for API testing and **Pipenv** for isolated environment management.

-----

## **Credits & License**

This project was developed as part of the **Meta Back-End Developer Capstone** Course on Coursera.

  - **Starter Code:** Provided by [Meta](https://www.coursera.org/meta)
  - **Implementation & Customization:** Completed by owner of this [GitHub Account](https://www.google.com/search?q=../../)

*This repository is for educational purposes and follows the licensing terms provided by Meta/Coursera in the original course materials.*

-----

# **About the Little Lemon API Project**

Little Lemon is a neighborhood bistro that required a transition from a simple website to a data-driven web application. In this capstone project, I moved beyond standard web pages to build a **fully functional Back-End API** that powers both the menu display and a real-time table booking system.

The project involves setting up a production-ready database, securing user registration, and ensuring the reliability of the system through rigorous unit testing.

## **Introduction**

This project represents the culmination of the Meta Back-End Developer specialization. It tests proficiency in Python, Django, MySQL, and API security.

**Goal**

The project requires the implementation of two primary systems:

1.  **The Menu API:** Enabling programmatic access to menu items with full CRUD (Create, Read, Update, Delete) capabilities.
2.  **The Table Booking API:** A secure system for managing restaurant reservations.

**Scenario**

Mario and Adrian, the owners of Little Lemon, want to scale their digital presence. To support a future mobile app and a modern frontend, they required a robust API. My role was to build the backend infrastructure that handles data storage, user authentication, and secure data transmission.

-----

# **Technical Implementation Steps**

### **Part 1 – Database & Model Setup**

  - **MySQL Integration:** Configured the project to use a **MySQL 9.x** database instance for production-grade data persistence.
  - **Model Definition:** Created the `Menu` and `Booking` models. The `Menu` model includes fields for `Title`, `Price`, and `Inventory`, while `Booking` manages reservation details.
  - **Migrations:** Managed schema updates using Django's migration system to ensure the MySQL tables correctly reflect the Python models.

### **Part 2 – API Development (DRF)**

  - **Serializers:** Developed `MenuSerializer` and `BookingSerializer` using `ModelSerializer` to convert complex database types into JSON.
  - **Generic Views:** Implemented `ListCreateAPIView` and `RetrieveUpdateAPIView` for the Menu system to streamline endpoint logic.
  - **ViewSets & Routers:** Utilized `ModelViewSet` and the `DefaultRouter` for the Booking API to automatically generate standardized RESTful routes.

### **Part 3 – Authentication & Security**

  - **Djoser Integration:** Implemented the **Djoser** library to handle user registration, login, and account management without manual view logic.
  - **Token Authentication:** Secured the Booking API using `rest_framework.authtoken`.
  - **Permissions:** Applied `IsAuthenticated` classes to restrict sensitive booking data to verified users.
  - **Insomnia Testing:** Validated security by generating Auth Tokens via POST requests and using them in request headers to access protected routes.

### **Part 4 – Quality Assurance**

  - **Model Testing:** Created `test_models.py` to verify string representations and data integrity of the Menu model.
  - **View Testing:** Developed `test_views.py` to simulate API calls and ensure the JSON output matches the expected serialized data.
  - **Environment Management:** Used `.gitignore` and `my.cnf` to keep local MySQL credentials secure and out of the public repository.

-----

## **How to Run the Project**

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   ```
2. **Setup Environment:**
   ```bash
   pipenv install
   pipenv shell
   ```
3. **Database Configuration:**
   - Ensure you have a MySQL server running and create a database named `LittleLemon`.
   - Navigate to the project root (where `manage.py` is located).
   - Create a folder named `db_config`.
   - Inside `db_config`, create a file named `my.cnf` using the sample format provided below.
4. **Apply Migrations:**
   ```bash
   python manage.py migrate
   ```
5. **Run Tests:**
   ```bash
   python manage.py test
   ```
6. **Start Server:**
   ```bash
   python manage.py runserver
   ```

---

## **Database Configuration Sample**

To connect this Django project to your MySQL instance, locate or create the `my.cnf` file in the following directory:
`littlelemon/db_config/my.cnf`

**Sample `my.cnf` content:**

```ini
# my.cnf
[client]
database = LittleLemon
user = root
password = ''
host = 127.0.0.1
port = 3306
default-character-set = utf8
```

> **Security Note:** The `db_config/` directory is included in the `.gitignore` file to ensure that local database credentials and sensitive configurations are never pushed to the public repository.
