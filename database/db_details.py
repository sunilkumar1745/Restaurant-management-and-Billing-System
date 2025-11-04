import mysql.connector
def connect_database():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="Your user name",
            password="Give Your Password",
            database="RestaurantBillingSystem"
        )
        return conn
    except mysql.connector.Error as err:
        print("Database connection error:", err)
        return None