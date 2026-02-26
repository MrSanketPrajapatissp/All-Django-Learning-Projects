from django.shortcuts import render

# Create your views here.

def home_view(request):
    
    return render(request, 'studentapp/index.html')    

def student_view(request):
    student = [
        {"name": "John Doe",
        "age": 20,
        "grade": "A"
    },
    {
        "name": "Jane Smith",
        "age": 22,
        "grade": "B"
    },
    {
        "name": "Alice Johnson",
        "age": 19,
        "grade": "A+"
    }
    ]

    Context = {
        "data": student
    }
    return render(request, 'studentapp/student_details.html', Context)
        
    return render(request, 'studentapp/student_details.html')