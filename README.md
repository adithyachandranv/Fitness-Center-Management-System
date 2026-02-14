# Fitness Center Management System

A comprehensive web-based management system for gyms and fitness centers, built with Django. This application streamlines operations by managing members, staff, workout plans, diet charts, attendance, and more.

## Features

-   **Member Management**: Register and manage member profiles, including measurement tracking.
-   **Staff Management**: Manage trainers and other staff members with photo uploads.
-   **Attendance System**: Track member attendance efficiently using **QR Codes**.
-   **Workout Plans**: Create and assign personalized workout routines to members.
-   **Nutrition & Diet**: Manage diet plans and nutritional guidance.
-   **Membership Plans**: Configure and manage different membership tiers and pricing.
-   **Equipment Management**: Track gym equipment inventory and maintenance.
-   **Training Sessions**: Schedule and manage training sessions.
-   **Authentication**: Secure login and registration system.

### User Portal

A dedicated mobile-friendly portal for members, accessible at `/portal/`.

-   **Dashboard**: Personalized home page with membership status, assigned plans, trainers, and upcoming sessions.
-   **Body Metrics**: Track weight, height, BMI, and body fat over time.
-   **Trainers**: Browse all active trainers with photos and specializations.
-   **Session Booking**: Book training sessions directly from trainer profiles.
-   **My Sessions**: View upcoming/past sessions with mark-complete functionality.
-   **QR Code**: Personal QR code for attendance check-in.
-   **Notification System**: Automatic alerts when new trainers, equipment, workout plans, diet plans, or membership plans are added. Bell icon with unread badge on the dashboard.
-   **Inactive Plan Restriction**: Members with expired or no membership plan can only access the home page and logout. All other features (metrics, QR, sessions, trainers, booking) are locked until the plan is renewed.

## Technologies Used

-   **Backend**: Django (Python)
-   **Database**: SQLite (default)
-   **Frontend**: HTML, CSS, JavaScript (Django Templates)
-   **Utilities**: 
    -   `qrcode` for generating attendance QR codes.
    -   `pillow` for image processing.
    -   `django-widget-tweaks` for form rendering.

## Prerequisites

-   Python 3.8 or higher installed.
-   pip (Python package installer).

## Installation

Follow these steps to set up the project locally:

1.  **Clone the Repository**

    ```bash
    git clone <repository-url>
    cd fitness_center
    ```

2.  **Create and Activate a Virtual Environment** (Recommended)

    *   **Windows**:
        ```bash
        python -m venv venv
        venv\Scripts\activate
        ```
    *   **macOS/Linux**:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply Database Migrations**

    Set up the initial database schema:

    ```bash
    python manage.py migrate
    ```

5.  **Create a Superuser** (Admin Access)

    Create an admin account to access the Django admin panel:

    ```bash
    python manage.py createsuperuser
    ```
    Follow the prompts to set a username, email, and password.

## Running the Application

1.  **Start the Development Server**

    ```bash
    python manage.py runserver
    ```

2.  **Access the Application**

    -   Open your web browser and go to: `http://127.0.0.1:8000/`
    -   Access the Admin Panel at: `http://127.0.0.1:8000/admin/` (Login with the superuser credentials created earlier).

## Project Structure

-   `fitness_center/`: Main project configuration.
-   `accounts/`: User authentication and account management.
-   `members/`: Member profiles and data.
-   `attendance/`: Attendance tracking functionality.
-   `workouts/`: Workout plan management.
-   `nutrition/`: Diet and nutrition plan management.
-   `equipment/`: Gym equipment inventory.
-   `staff/`: Staff and trainer management.
-   `membership_plans/`: Membership tier configuration.
-   `training_sessions/`: Scheduling for training sessions.
-   `user_portal/`: Member-facing portal (views, models, signals, context processors).
-   `templates/`: HTML templates for the application.
-   `static/`: Static files (CSS, JS, Images).
-   `media/`: User-uploaded content (photos, QR codes).

## Test Accounts

| Username | Password | Role | Status |
|---|---|---|---|
| `expired_user1` | `test1234` | Member (Rahul Sharma) | Expired plan |
| `expired_user2` | `test1234` | Member (Priya Nair) | No plan assigned |

Use these accounts to test inactive member restrictions at `/portal/login/`.
