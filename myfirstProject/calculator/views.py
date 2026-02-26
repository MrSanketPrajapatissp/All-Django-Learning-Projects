from http.client import HTTPResponse
from django.shortcuts import render

# Create your views here.
def addition_view(request,num1,num2):
    a = num1
    b = num2
    result = a + b
    return HTTPResponse(f"<h2>addition of {a} and {b} is {result}</h2>")


def factorial_view(request,num1):
    n = num1
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
        
    return HTTPResponse(f"<h2>factorial of {n} is {fact}</h2>")