from django.shortcuts import render

def employee_details(request):
    employees = [
        {"id": 101, "name": "Rambabu", "designation": "Software Developer", "salary": 50000},
        {"id": 102, "name": "Rahul", "designation": "Python Developer", "salary": 45000},
        {"id": 103, "name": "Priya", "designation": "Tester", "salary": 40000},
        {"id": 104, "name": "Anjali", "designation": "UI Developer", "salary": 42000},
    ]

    return render(request, "home.html", {"employees": employees})