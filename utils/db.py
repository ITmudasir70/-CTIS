from flask_mysqldb import MySQL

# Create MySQL object
mysql = MySQL()

def init_db(app):

    # Database Configuration
    app.config['MYSQL_HOST'] = 'localhost'
    app.config['MYSQL_USER'] = 'root'
    app.config['MYSQL_PASSWORD'] = 'mudasir056'
    app.config['MYSQL_DB'] = 'ctis_db'

    # Initialize MySQL
    mysql.init_app(app)