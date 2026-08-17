from django.shortcuts import render
import random


monday_list = ['помыть посуду', 'погулять с собакой']
tuesday_list = ['сходить в магазин', 'почитать книгу']
wednesday_list = ['Приготовить ужин', 'Убраться в комнате']
thursday_list = ['Полить цветы', 'Позвонить другу']
friday_list = ['Посмотреть фильм', 'Отдохнуть']
saturday_list = ['Поехать на дачу', 'встретиться с друзьями']
sunday_list = ['Постирать вещи', 'Планирование недели']


def index(request):
    return render(request, 'index.html')


def monday(request):
    todo_list = monday_list.copy()
    random.shuffle(todo_list)
    return render(request, 'monday.html', {"todo_list": todo_list})


def tuesday(request): 
    todo_list = tuesday_list.copy()
    random.shuffle(todo_list)
    return render(request, 'tuesday.html', {"todo_list": todo_list})


def wednesday(request): 
    todo_list = wednesday_list.copy()
    random.shuffle(todo_list)
    return render(request, 'wednesday.html', {"todo_list": todo_list})


def thursday(request): 
    todo_list = thursday_list.copy()
    random.shuffle(todo_list)
    return render(request, 'thursday.html', {"todo_list": todo_list})


def friday(request): 
    todo_list = friday_list.copy()
    random.shuffle(todo_list)
    return render(request, 'friday.html', {"todo_list": todo_list})


def saturday(request): 
    todo_list = saturday_list.copy()
    random.shuffle(todo_list)
    return render(request, 'saturday.html', {"todo_list": todo_list})


def sunday(request): 
    todo_list = sunday_list.copy()
    random.shuffle(todo_list)
    return render(request, 'sunday.html', {"todo_list": todo_list})


