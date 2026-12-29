Little Lemon Web Application - Back-End Developer Capstone
============================================================

A Django REST Framework API for the Little Lemon restaurant, with a MySQL
database, user registration and token authentication, menu and table booking
APIs, unit tests, and a static HTML home page served by Django.

Setup
-----
1. Install the dependencies:        pipenv install
2. Activate the environment:        pipenv shell
3. Create the MySQL database:       CREATE DATABASE littlelemon;
   (settings.py connects as user "root" on 127.0.0.1:3306 - adjust there
   if your local MySQL credentials differ)
4. Run the migrations:              python manage.py migrate
5. Start the server:                python manage.py runserver
6. Run the unit tests:              python manage.py test

API paths to test (use Insomnia or any REST client)
---------------------------------------------------
Home page (static HTML served by Django):
    GET     /

User registration and authentication:
    POST    /api/registration/          Register a new user.
                                        Body: {"username", "email", "password"}
                                        Returns the user and an auth token.
    POST    /api/token/login/           Obtain an auth token (Djoser).
                                        Body: {"username", "password"}
    POST    /api/users/                 Register a user (Djoser).
    GET     /api/users/me/              Current user (token required).

    For authenticated requests, add the header:
        Authorization: Token <your-token>

Menu API (token authentication required):
    GET     /api/menu/                  List all menu items.
    POST    /api/menu/                  Add a menu item.
                                        Body: {"title", "price", "inventory"}
    GET     /api/menu/<id>/             Retrieve a single menu item.
    PUT     /api/menu/<id>/             Update a menu item.
    DELETE  /api/menu/<id>/             Delete a menu item.

Table booking API (token authentication required):
    GET     /api/bookings/              List all bookings.
    POST    /api/bookings/              Create a booking.
                                        Body: {"name", "no_of_guests", "booking_date"}
    GET     /api/bookings/<id>/         Retrieve a single booking.
    PUT     /api/bookings/<id>/         Update a booking.
    DELETE  /api/bookings/<id>/         Delete a booking.

Admin:
    /admin/                             Django admin (create a superuser with
                                        python manage.py createsuperuser).
