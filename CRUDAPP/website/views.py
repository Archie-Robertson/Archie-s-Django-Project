from django.shortcuts import render

def home(request):
    return render(request, 'pages/index.html')

def login(request):
    return render(request, 'pages/login.html')

#REGISTER A USER
def register(request):
    #MAKE A FORM FROM FORMS.PY
    form = CreateUserForm()

    if request.method == "POST":
        #CREATE FORM WITH USERS SUMMITED DATA
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save() #SAVE TO DATABASE
    context = {'form': form}
    #PRINT(CONTEXT)

    return render(request, 'website/register.html')