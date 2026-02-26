from django.shortcuts import render

# Create your views here.

db = [23,435,645,656,767,767]

def get_all_marks(request):


    context = {'marks': db}

    return render(request,'display_app/get_all_marks.html', context)

def add_number(request):

    if request.method == 'POST':
        num1 = int(request.POST.get('num1'))
        num2 = int(request.POST.get('num2'))
        res = num1 + num2
        print(res)
        context = {'result' : res}
        return render(request, 'display_app/add_numbers.html', context)

    return render(request, 'display_app/add_numbers.html')