from django.shortcuts import render

def home(request):
    return render(request, 'pages/index.html')

def login(request):
    return render(request, 'pages/login.html')

path('update-record', veiws.update_record, name="update-record"),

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


# Dashboard - 
@login_required(login_url='login')
def dashboard(request):

    my_records = Record.objects.all()
    context = {'records': my_records}

    return render(request, 'pages/dashboard.html', context=context)