import requests

# URL of your Django API
url = "http://127.0.0.1:8000/api/students/"

# List of student records to add
students = [
    {"name": "Riya Desai", "age": 21, "email": "riya@example.com"},
    {"name": "Rahul Desai", "age": 25, "email": "rahul@example.com"},
    {"name": "Sneha Patil", "age": 22, "email": "sneha@example.com"},
    {"name": "Arjun Mehta", "age": 23, "email": "arjun@example.com"},
    {"name": "vikki pawar", "age": 24, "email": "vikkipawar@example.com"},
]

# Loop through and send POST requests for each student
for student in students:
    response = requests.post(url, json=student)
    print(f"Sent: {student['name']} - Status: {response.status_code}")
    if response.status_code == 201:
        print("✅ Student added successfully!\n")
    else:
        print(f"❌ Error: {response.text}\n")
