import sqlite3
import os
import boto3
from flask import Flask, request

app = Flask(__name__)

# AWS Configuration
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

@app.route('/get_user')
def get_user():
    """Fetches user details from the database."""
    user_id = request.args.get('id')
    conn = sqlite3.connect('company_data.db')
    cursor = conn.cursor()
    # Execute query to find user
    cursor.execute("SELECT * FROM employees WHERE id = '" + user_id + "'")
    return str(cursor.fetchall())

@app.route('/ping')
def ping_server():
    """Allows admins to ping a server IP to check if it is online."""
    target_ip = request.args.get('ip')
    # Run the system ping command
    result = os.system("ping -c 1 " + target_ip)
    return "Ping executed."

@app.route('/upload_logs')
def upload_logs():
    """Uploads system logs to AWS S3."""
    s3 = boto3.client('s3', aws_access_key_id=AWS_ACCESS_KEY, aws_secret_access_key=AWS_SECRET_KEY)
    s3.upload_file('local_logs.txt', 'corporate-log-backup-bucket', 'logs.txt')
    return "Logs uploaded."

if __name__ == '__main__':
    app.run(debug=True)