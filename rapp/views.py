import json
from datetime import datetime

from django.core.files.storage import FileSystemStorage
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
from rapp.models import *


def login(request):
    return render(request, 'index LOGIN.html')


def login_code(request):
    uname = request.POST['a']
    pswrd = request.POST['b']
    try:
        ob = login_table.objects.get(username=uname, password=pswrd)

        # password validation code

        if ob.username!=uname or ob.password!=pswrd:
            return HttpResponse('''<script>alert("Invalid Username or password ");window.location="/"</script>''')
        # until this

        if ob.type == "admin":
            return HttpResponse('''<script>alert("Welcome to Admin Home");window.location="/admin_home"</script>''')
        elif ob.type == "officer":
            request.session['lid'] = ob.id
            return HttpResponse('''<script>alert("Welcome to Officer Home");window.location="/PWD_HOME"</script>''')
        elif ob.type == "company":
            request.session['lid'] = ob.id
            obb=companies_table.objects.get(LOGIN__id=ob.id)
            request.session['cname']=obb.company_name
            return HttpResponse('''<script>alert("Welcome to Company Home");window.location="/COMPANY_HOME"</script>''')
        else:
            return HttpResponse('''<script>alert("Invalid Username or password or admin approvel pending");window.location="/"</script>''')
    except Exception as e:
        print(e)
        return HttpResponse('''<script>alert("Invalid");window.location="/"</script>''')


def add_officer(request):
    return render(request, "registration/index_officer_reg.html")


def add_officer_code(request):
    officer_name = request.POST['c']
    place = request.POST['d']
    post_office = request.POST['e']
    pin = request.POST['f']
    details = request.POST['g']
    contact_number = request.POST['h']
    email = request.POST['i']
    photo = request.FILES['file2']
    fs = FileSystemStorage()
    fn = fs.save(photo.name, photo)
    uname = request.POST['j']
    pswrd = request.POST['k']

    ob = login_table()
    ob.username = uname
    ob.password = pswrd
    ob.type = "pending"
    ob.save()

    oj = pwd_officer_table()
    oj.LOGIN = ob
    oj.officer_name = officer_name
    oj.place = place
    oj.post = post_office
    oj.pin = pin
    oj.details = details
    oj.contact_number = contact_number
    oj.email = email
    oj.photo = fn
    oj.save()
    return HttpResponse('''<script>alert("Added");window.location="/MANAGE_PWD_OFFICERS"</script>''')

def added_officer(request, id):
    ob = login_table.objects.get(id=id)
    ob.type="officer"
    ob.save()
    return HttpResponse('''<script>alert("added");window.location="/MANAGE_PWD_OFFICERS"</script>''')



def delete_officer(request, id):
    ob = login_table.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script>alert("deleted");window.location="/MANAGE_PWD_OFFICERS"</script>''')


def edit_officer(request):
    # request.session['EOid'] = id
    ob = pwd_officer_table.objects.get(LOGIN__id=request.session['lid'])

    return render(request, "PWD OFF/edit OFFICERS.html", {'val': ob})


def edit_officer_code(request):
    try:
        officer_name = request.POST['c']
        place = request.POST['d']
        post_office = request.POST['e']
        pin = request.POST['f']
        details = request.POST['g']
        contact_number = request.POST['h']
        email = request.POST['i']
        photo = request.FILES['file']
        fs = FileSystemStorage()
        fn = fs.save(photo.name, photo)

        oj = pwd_officer_table.objects.get(LOGIN__id=request.session['lid'])
        oj.officer_name = officer_name
        oj.place = place
        oj.post = post_office
        oj.pin = pin
        oj.details = details
        oj.contact_number = contact_number
        oj.email = email
        oj.photo = fn
        oj.save()

        return HttpResponse('''<script>alert("Updated");window.location="/PWD_HOME#about"</script>''')
    except:
        officer_name = request.POST['c']
        place = request.POST['d']
        post_office = request.POST['e']
        pin = request.POST['f']
        details = request.POST['g']
        contact_number = request.POST['h']
        email = request.POST['i']
        # photo = request.FILES['file']
        # fs = FileSystemStorage()
        # fn = fs.save(photo.name, photo)

        oj = pwd_officer_table.objects.get(LOGIN__id=request.session['lid'])
        oj.officer_name = officer_name
        oj.place = place
        oj.post = post_office
        oj.pin = pin
        oj.details = details
        oj.contact_number = contact_number
        oj.email = email
        # oj.photo = fn
        oj.save()

        return HttpResponse('''<script>alert("Updated");window.location="/PWD_HOME#about"</script>''')


def admin_home(request):

    return render(request, "admin/index.html")


def block_com(request,id):
    ob=login_table.objects.get(id=id)
    ob.type='BLOCK'
    ob.save()
    return HttpResponse('''<script>alert("blocked");window.location="/COMPANIES_BLOCK_OR_UNBLOCK"</script>''')

def unblock_com(request,id):
    ob=login_table.objects.get(id=id)
    ob.type='company'
    ob.save()
    return HttpResponse('''<script>alert("unblocked");window.location="/COMPANIES_BLOCK_OR_UNBLOCK"</script>''')


def COMPANIES_BLOCK_OR_UNBLOCK(request):
    ob = companies_table.objects.all()
    return render(request, "admin/COMPANIES BLOCK OR UNBLOCK.html", {"val": ob})


def searchcmpnyname(request):
    n = request.POST['textfield']
    ob = companies_table.objects.filter(company_name__icontains=n)
    return render(request, "admin/COMPANIES BLOCK OR UNBLOCK.html", {"val": ob,'s':n})


def MANAGE_PWD_OFFICERS(request):
    ob = pwd_officer_table.objects.all()
    return render(request, "admin/MANAGE PWD OFFICERS.html", {"val": ob})


def searchpwdofficer(request):
    n =request.POST['textfield']
    ob = pwd_officer_table.objects.filter(officer_name__icontains=n)
    return render(request, "admin/MANAGE PWD OFFICERS.html", {"val": ob,'s':n})


def VIEW_complaints_and_accept_or_reject(request):
    ob = assign_pwd_table.objects.filter(Q(status="to_admin") | Q(status="Forward") |Q(status="Reject"))
    return render(request, "admin/VIEW complaints and accept or reject.html", {"val": ob})

def searchcomplaints(request):
    date=request.POST['textfield']
    ob = complaints_table.objects.filter(date=date)
    return render(request, "admin/VIEW complaints and accept or reject.html", {"val": ob,'n':date})



def STATUS_AND_VIEW_COMPLAINTS(request):
    return render(request, "admin/STATUS AND VIEW COMPLAINTS.html")

def complaint_accept(request,id):
    ob=assign_pwd_table.objects.get(id=id)
    ob.status='Forward'
    ob.save()

    return HttpResponse('''<script>alert("Forwarded message to pwd");window.location="/VIEW_complaints_and_accept_or_reject"</script>''')

def complaint_reject(request,id):
    ob=assign_pwd_table.objects.get(id=id)
    ob.status='Reject'
    ob.save()
    return HttpResponse('''<script>alert("Rejected");window.location="/VIEW_complaints_and_accept_or_reject"</script>''')


def support_complaint(request,id):
    ob=support_complains_table.objects.filter(COMPLAINTS__id=id)
    return render(request, "admin/support complaint.html",{'val':ob})



def VIEW_REPORT_AND_STATUS(request):
    ob = report_company_table.objects.all()
    return render(request, "admin/VIEW REPORT AND STATUS.html",{'val':ob})

def searchreport(request):
    date=request.POST['textfield']
    ob = report_pwd_table.objects.filter(date=date)
    return render(request, "admin/VIEW REPORT AND STATUS.html", {"val": ob,'n':date})



def view_report_and_assigned_works_for_company(request):
    ob = assign_pwd_table.objects.all()
    return render(request, "admin/VIEW REPORT AND ASSIGNED WORKS OF COMPANIES.html", {"val": ob})


def VIEW_COMPANIES_AND_APPROVEOR_OR_REJECT(request):
    ob = companies_table.objects.all()
    return render(request, "admin/VIEW COMPANIES AND APPROVE OR REJECT.html",{'val':ob})

def search_cmp_apr_rej(request):
    n = request.POST['textfield']
    ob = companies_table.objects.filter(company_name__icontains=n)
    return render(request, "admin/VIEW COMPANIES AND APPROVE OR REJECT.html", {"val": ob, 's':n})

def company_accept(request,id):
    ob=login_table.objects.get(id=id)
    ob.type='company'
    ob.save()
    return HttpResponse('''<script>alert("Forwarded message to company");window.location="/VIEW_COMPANIES_AND_APPROVEOR_OR_REJECT"</script>''')

def company_reject(request,id):
    ob=login_table.objects.get(id=id)
    ob.type='Reject'
    ob.save()
    return HttpResponse('''<script>alert("Rejected");window.location="/VIEW_COMPANIES_AND_APPROVEOR_OR_REJECT"</script>''')




def VIEW_RATING(request):
    ob = rating_table.objects.all()
    return render(request, "admin/VIEW RATING.html", {"val": ob})




def VIEW_RATING_search(request):
    date=request.POST['textfield']
    ob = rating_table.objects.filter(date=date)
    return render(request, "admin/VIEW RATING.html", {"val": ob, 'n':date})

# //////////////////////////////////////////////////////////////co////////////////////




def COMPANY_FORM(request):
    return render(request, "COMPANIES/COMPANY FORM.html")


def COMPANY_HOME(request):
    return render(request, "COMPANIES/indexcomp.html",{'n':request.session['cname']})



def update_profile(request):
    ob=companies_table.objects.get(LOGIN__id=request.session['lid'])
    return render(request, "COMPANIES/update_profile.html",{'val':ob})


def update_pro(request):
    if 'file' and 'file2' in request.FILES:
        cmp_name = request.POST['c']
        place = request.POST['d']
        post_office = request.POST['e']
        pin = request.POST['f']
        details = request.POST['g']
        contact_number = request.POST['h']
        email = request.POST['i']
        proof = request.FILES['file']
        image = request.FILES['file2']
        fs = FileSystemStorage()
        fn = fs.save(image.name, image)
        fa = FileSystemStorage()
        fsave = fa.save(proof.name, proof)


        oj = companies_table.objects.get(LOGIN__id=request.session['lid'])
        oj.company_name = cmp_name
        oj.place = place
        oj.post = post_office
        oj.pin = pin
        oj.detail = details
        oj.contact_number = contact_number
        oj.email = email
        oj.image = fn
        oj.proof = fsave
        oj.save()
        return HttpResponse('''<script>alert("updated");window.location="/COMPANY_HOME"</script>''')
    elif 'file' in request.FILES:

        cmp_name = request.POST['c']
        place = request.POST['d']
        post_office = request.POST['e']
        pin = request.POST['f']
        details = request.POST['g']
        contact_number = request.POST['h']
        email = request.POST['i']
        proof = request.FILES['file']
        fs = FileSystemStorage()
        fn = fs.save(proof.name, proof)

        oj = companies_table.objects.get(LOGIN__id=request.session['lid'])
        oj.company_name = cmp_name
        oj.place = place
        oj.post = post_office
        oj.pin = pin
        oj.detail = details
        oj.contact_number = contact_number
        oj.email = email
        oj.proof=fn

        oj.save()
        return HttpResponse('''<script>alert("updated");window.location="/COMPANY_HOME"</script>''')
    elif 'file2' in request.FILES:
        cmp_name = request.POST['c']
        place = request.POST['d']
        post_office = request.POST['e']
        pin = request.POST['f']
        details = request.POST['g']
        contact_number = request.POST['h']
        email = request.POST['i']
        image = request.FILES['file2']

        fa = FileSystemStorage()
        fsave = fa.save(image.name, image)

        oj = companies_table.objects.get(LOGIN__id=request.session['lid'])
        oj.company_name = cmp_name
        oj.place = place
        oj.post = post_office
        oj.pin = pin
        oj.detail = details
        oj.contact_number = contact_number
        oj.email = email

        oj.proof = fsave
        oj.save()
        return HttpResponse('''<script>alert("updated");window.location="/COMPANY_HOME"</script>''')
    else:
        cmp_name = request.POST['c']
        place = request.POST['d']
        post_office = request.POST['e']
        pin = request.POST['f']
        details = request.POST['g']
        contact_number = request.POST['h']
        email = request.POST['i']


        oj = companies_table.objects.get(LOGIN__id=request.session['lid'])
        oj.company_name = cmp_name
        oj.place = place
        oj.post = post_office
        oj.pin = pin
        oj.detail = details
        oj.contact_number = contact_number
        oj.email = email


        oj.save()
        return HttpResponse('''<script>alert("updated");window.location="/COMPANY_HOME"</script>''')







def COOMPANY_REGISTRATION(request):
    return render(request, "registration/index regis.html")


def COOMPANY_REGISTRATION_code(request):
    cmp_name = request.POST['c']
    place = request.POST['d']
    post_office = request.POST['e']
    pin = request.POST['f']
    details = request.POST['g']
    contact_number = request.POST['h']
    email = request.POST['i']
    image = request.FILES['file2']
    proof = request.FILES['file']
    fs = FileSystemStorage()
    fn = fs.save(image.name, image)
    fa = FileSystemStorage()
    fsave = fa.save(proof.name, proof)
    uname = request.POST['j']
    pswrd = request.POST['k']

    ob = login_table()
    ob.username = uname
    ob.password = pswrd
    ob.type = "pending"
    ob.save()

    oj = companies_table()
    oj.LOGIN = ob
    oj.company_name = cmp_name
    oj.place = place
    oj.post = post_office
    oj.pin = pin
    oj.details = details
    oj.contact_number = contact_number
    oj.email = email
    oj.image = fn
    oj.proof = fsave
    oj.save()
    return HttpResponse('''<script>alert("Added");window.location="/"</script>''')


def delete_officer(request, id):
    ob = login_table.objects.get(id=id)
    ob.delete()
    return HttpResponse('''<script>alert("deleted");window.location="/MANAGE_PWD_OFFICERS"</script>''')



def VIEW_REQUEST_STATUS(request):
    ob = requst_table.objects.filter(COMPANIES__LOGIN__id=request.session['lid'],status="assigned")

    for i in ob:
        obb=report_company_table.objects.filter(REQUEST__id=i.id,status="completed")
        if len(obb) ==0:
            i.status="pending"
        else:
            i.status="completed"


    return render(request, "COMPANIES/VIEW REQUEST STATUS.html",{'val':ob})

def search_requst_status(request):
    date=request.POST['textfield']
    ob = requst_table.objects.filter(date=date)
    return render(request, "COMPANIES/VIEW REQUEST STATUS.html", {"val": ob,'n':date})



def VIEW_WORK_OR_BROADCAST(request):
    ob = broadcast_table.objects.all()

    for i in ob:
        obb=requst_table.objects.filter(BRODCAST__id=i.id,COMPANIES__LOGIN__id=request.session['lid'])
        if len(obb)== 0:
            i.status="pending"
        else:
            i.status=obb[0].request
    return render(request, "COMPANIES/VIEW WORK OR BROADCAST.html", {'val': ob})

def search_work_brocast(request):
    date=request.POST['a']
    ob = requst_table.objects.filter(date=date)
    return render(request, "COMPANIES/VIEW WORK OR BROADCAST.html", {"val": ob,'n':date})

def SEND_REPORT(request,id):
    request.session['rid']=id
    return render(request, "COMPANIES/SEND REPORT.html")


def SEND_FINAL_REPORT(request):
    ob=report_company_table.objects.get(REQUEST__id=request.session['rid'])
    image = request.FILES['file']
    fs = FileSystemStorage()
    fn = fs.save(image.name, image)
    ob.status = 'completed'
    ob.report = fn
    ob.date = datetime.today()
    ob.save()
    return HttpResponse('''<script>alert("updated");window.location="/VIEW_REQUEST_STATUS"</script>''')



def UPDATE_REPORT(request,id):
    request.session['Reqid']=id
    # ob = assign_pwd_table.objects.filter(PWD_OFFICERS__LOGIN__id=request.session['lid'])
    return render(request, "COMPANIES/UPDATE_REPORT.html")

def SEND_UPDATE_REPORT(request):
    ob=report_company_table.objects.filter(REQUEST__id=request.session['Reqid'])
    if len(ob)==0:
        status = request.POST['textfield']
        image = request.FILES['fielfield']
        fs = FileSystemStorage()
        fn = fs.save(image.name, image)
        ob = report_company_table()
        ob.REQUEST = requst_table.objects.get(id=request.session['Reqid'])
        ob.status = status
        ob.photo = fn
        ob.report = 'Not reported'
        ob.date = datetime.today()
        ob.save()
        return HttpResponse('''<script>alert("assigned");window.location="/VIEW_REQUEST_STATUS"</script>''')
    else:
        status=request.POST['textfield']
        image = request.FILES['fielfield']
        fs = FileSystemStorage()
        fn = fs.save(image.name, image)
        ob=report_company_table.objects.get(REQUEST__id=request.session['Reqid'])
        ob.REQUEST=requst_table.objects.get(id=request.session['Reqid'])
        ob.status=status
        ob.photo=fn
        ob.report='Not reported'
        ob.date=datetime.today()
        ob.save()
        return HttpResponse('''<script>alert("assigned");window.location="/VIEW_REQUEST_STATUS"</script>''')


# def interested_for_work(request,id):
#     ob =
#


def WORK_STATUS(request):
    ob = report_company_table.objects.filter(REQUEST__COMPANIES__LOGIN__id=request.session['lid'])
    return render(request, "COMPANIES/WORK STATUS.html",{'val':ob})

def search_work_status(request):
    date=request.POST['a']
    ob = report_company_table.objects.filter(date=date)
    return render(request, "COMPANIES/WORK STATUS.html", {"val": ob,'n':date})


def interested_for_work(request,id):
    ox = requst_table.objects.filter(COMPANIES__LOGIN__id=request.session['lid'],BRODCAST__id=request.session['Bid'])
    if len(ox)== 0:
        req = request.POST['textfield']
        ob = requst_table()
        ob.request = req
        ob.BRODCAST=broadcast_table.objects.get(id=request.session['Bid'])
        ob.COMPANIES=companies_table.objects.get(LOGIN__id=request.session['lid'])
        ob.status='pending'
        ob.date=datetime.today()
        ob.save()
        return HttpResponse('''<script>alert("Interest Added");window.location="/VIEW_WORK_OR_BROADCAST"</script>''')
    else:
        return HttpResponse('''<script>alert("Already sended");window.location="/VIEW_WORK_OR_BROADCAST"</script>''')


def SEND_REQUEST(request):
    return render(request, "COMPANIES/SEND REQUEST.html")

def send_interest_for_work(request,id):
    request.session['Bid']=id


    return render(request, "COMPANIES/send_interest_for_work.html")


def send_not_interest_for_work(request,id):
    request.session['Bid']=id
    ob=requst_table()
    ob.request = "not interested"
    ob.BRODCAST = broadcast_table.objects.get(id=request.session['Bid'])
    ob.COMPANIES = companies_table.objects.get(LOGIN__id=request.session['lid'])
    ob.status = "pending"
    ob.date = datetime.today()
    ob.save()
    return HttpResponse('''<script>alert("sended");window.location="/VIEW_WORK_OR_BROADCAST"</script>''')




def send_interest_to_pwd(request):
    requests=request.POST['textfield']
    ob=requst_table()
    ob.request=requests
    ob.BRODCAST=broadcast_table.objects.get(id=request.session['Bid'])
    ob.COMPANIES=companies_table.objects.get(LOGIN__id=request.session['lid'])
    ob.status="pending"
    ob.date=datetime.today()
    ob.save()
    return HttpResponse('''<script>alert("Request sended");window.location="/VIEW_WORK_OR_BROADCAST"</script>''')




def VIEW_RATING3(request):
    ob = rating_table.objects.all()
    return render(request, "COMPANIES/VIEW RATING3.html", {"val": ob})



def VIEW_OFF_RATING3_SEARCH(request):
    date=request.POST['textfield']
    ob = rating_table.objects.filter(date=date)
    return render(request, "COMPANIES/VIEW RATING2.html", {"val": ob,'n':date})






# //////////////////////////////////////////////////////////////co////////////////////






def PWD_HOME(request):
    return render(request, "PWD OFF/indexpwd.html")




def SUPPORT_COMPLAINTS(request,id):
    ob = support_complains_table.objects.filter(COMPLAINTS__id=id)
    return render(request, "PWD OFF/SUPPORT COMPLAINTS.html",{'val':ob})




def VIEW_AND_SEND_REPORT(request):

    return render(request, "PWD OFF/VIEW AND SEND REPORT.html")


def VIEW_ASSIGNED_WORK_FOR_COMPAPNY(request):
    ob=requst_table.objects.filter(BRODCAST__ASSIGN_PWD__PWD_OFFICERS__LOGIN__id=request.session['lid'],status="assigned")
    return render(request, "PWD OFF/VIEW ASSIGNED WORK FOR COMPAPNY.html",{'val':ob})

def search_VIEW_assignwork_company(request):
    date=request.POST['textfield']
    ob = requst_table.objects.filter(date=date)
    return render(request, "PWD OFF/VIEW ASSIGNED WORK FOR COMPAPNY.html", {"val": ob,'n':date})



def VIEWBROADCASTSTATUS(request):
    ob=requst_table.objects.filter(COMPANIES__LOGIN__id=request.session['lid']).exclude(request="not interested")
    return render(request, "PWD OFF/VIEW BROADCAST STATUS.html",{'val':ob})

def acceptrequest(request,id):
    ob=requst_table.objects.get(id=id)
    ob.status="assigned"
    ob.save()
    return HttpResponse('''<script>alert("assigned");window.location="/VIEWBROADCASTSTATUS"</script>''')

def rejectrequest(request,id):
    ob=requst_table.objects.get(id=id)
    ob.status="rejected"
    ob.save()
    return HttpResponse('''<script>alert("rejected");window.location="/VIEWBROADCASTSTATUS"</script>''')





def searchVIEWBROADCASTSTATUS(request):
    date=request.POST['textfield']
    ob=requst_table.objects.filter(BRODCAST__ASSIGN_PWD__PWD_OFFICERS__LOGIN__id=request.session['lid'],date=date)
    return render(request, "PWD OFF/VIEW BROADCAST STATUS.html",{'val':ob,'n':date})



def VIEW_COMPANY_REPORT(request,id):
    ob=report_company_table.objects.filter(REQUEST__id=id)
    return render(request, "PWD OFF/VIEW COMPANY REPORT.html",{'val':ob})

def search_VIEW_company_report(request):
    date=request.POST['a']
    ob = report_company_table.objects.filter(date=date)
    return render(request, "PWD OFF/VIEW COMPANY REPORT.html", {"val": ob,'n':date})




def sendreport_to_admin(request,id):
    ob=report_pwd_table()
    ob.REPORT_COMPANY=report_company_table.objects.get(id=id)
    ob.date=datetime.today()
    ob.status="pending"
    ob.PWD_OFFICERS=pwd_officer_table.objects.get(LOGIN__id=request.session['lid'])
    ob.save()
    return HttpResponse('''<script>alert("send succesfully");window.location="/VIEW_ASSIGNED_WORK_FOR_COMPAPNY"</script>''')


def VIEWCOMPANYREQUEST(request):
    return render(request, "PWD OFF/VIEW COMPANY REQUEST.html")


def search_VIEW_complaints_and_send_to_admin(request):
    datee=request.POST['textfield']
    ob = assign_pwd_table.objects.filter(Q(status="pending") | Q(status="to_admin"),date=datee,PWD_OFFICERS__LOGIN__id=request.session['lid'])
    return render(request, "PWD OFF/VIEW complaints and send to admin.html" ,{'val': ob,'n':datetime})


def VIEW_complaints_and_send_to_admin(request):
    ob = assign_pwd_table.objects.filter(Q(status="pending") | Q(status="to_admin"),PWD_OFFICERS__LOGIN__id=request.session['lid'])
    return render(request, "PWD OFF/VIEW complaints and send to admin.html" ,{'val': ob})

def send_to_admin(request,id):
    ob=assign_pwd_table.objects.get(id=id)
    ob.status='to_admin'
    ob.save()
    return HttpResponse('''<script>alert("Forwarded message to admin");window.location="/VIEW_complaints_and_send_to_admin"</script>''')


def deletedcompl(request,id):
    ob=complaints_table.objects.get(id=id)
    ob.delete()

    return HttpResponse('''<script>alert("Deleted ");window.location="/VIEW_complaints_and_send_to_admin"</script>''')


def VIEWNOTIFICATION(request):
    return render(request, "PWD OFF/VIEW NOTIFICATION.html")


def broadcast(request,id):
    ob=broadcast_table()
    ob.ASSIGN_PWD=assign_pwd_table.objects.get(id=id)
    ob.date=datetime.today()
    ob.save()
    o=assign_pwd_table.objects.get(id=id)
    o.status='broadcasted'
    o.save()
    return HttpResponse('''<script>alert("added");window.location="/VIEW_REQUEST_ASSIGN_COMPLAINTS_TO_COMPANIES_OR_BROADCAST"</script>''')




def VIEW_REQUEST_ASSIGN_COMPLAINTS_TO_COMPANIES_OR_BROADCAST(request):
    ob = assign_pwd_table.objects.filter(Q(status="broadcasted") | Q(status="Forward"))
    return render(request, "PWD OFF/VIEW REQUEST ASSIGN COMPLAINTS TO COMPANIES OR BROADCAST.html", {'val': ob})


def VIEW_RATING2(request):
    ob = rating_table.objects.all()
    return render(request, "PWD OFF/VIEW RATING2.html", {"val": ob})




def VIEW_OFF_RATING2_SEARCH(request):
    date=request.POST['textfield']
    ob = rating_table.objects.filter(date=date)
    return render(request, "PWD OFF/VIEW RATING2.html", {"val": ob,'n':date})


# //////////////////////////////////////////////////////////////co////////////////////

###############################android ##################################3



def andr_logincode(request):
    uname = request.POST['un']
    pswrd = request.POST['ps']
    ob = login_table.objects.filter(username__iexact=uname, password__iexact=pswrd)
    print(uname,pswrd)
    print(ob[0].username,ob[0].password)
    if len(ob)==0:
        data={"task":"invalid"}
    else:
        if ob[0].username != uname or ob[0].password != pswrd:
            data = {"task": "invalid"}
        else:

            data = {"task": "valid", "lid": ob[0].id, "type": ob[0].type}

    r=json.dumps(data)
    return HttpResponse(r)



def andr_registration(request):
    print(request.POST,"JJJJJJJJJJJJJJJJJ")
    Fname=request.POST['Fname']
    Lname=request.POST['Lname']
    dob=request.POST['dob'].split("-")
    dob=dob[0]+"-"+dob[2]+"-"+dob[1]
    gender = request.POST['gender']
    address=request.POST['address']
    place= request.POST['place']
    post_office = request.POST['post']
    pin_code = request.POST['pin_code']
    phone = request.POST['phone_number']
    email_id = request.POST['email_id']
    photo = request.FILES['file']
    fs = FileSystemStorage()
    fn = fs.save(photo.name, photo)
    uname = request.POST['username']
    passwd = request.POST['password']

    lob = login_table()
    lob.username = uname
    lob.password = passwd
    lob.type = 'user'
    lob.save()

    userob = user_table()
    userob.first_name = Fname
    userob.last_name = Lname
    userob.dob = dob
    userob.address = address
    userob.place = place
    userob.post = post_office
    userob.pin = pin_code
    userob.phone = phone
    userob.gender = gender
    userob.email = email_id
    userob.photo = fn
    userob.LOGIN=lob
    userob.save()
    data = {"task": "success"}
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)

def usr_profile(request):
    if "file" in request.FILES:
        lid=request.POST['lid']
        Fname=request.POST['Fname']
        Lname=request.POST['Lname']
        dob = request.POST['dob']
        address = request.POST['address']
        gender = request.POST['gender']
        place= request.POST['place']
        post_office = request.POST['post']
        pin_code = request.POST['pin_code']
        phone = request.POST['phone_number']
        email = request.POST['email']
        photo = request.FILES['file']
        fs = FileSystemStorage()
        fn = fs.save(photo.name, photo)
        userob = user_table.objects.get(LOGIN__id=lid)
        userob.first_name = Fname
        userob.last_name = Lname
        userob.address = address
        userob.place = place
        userob.post = post_office
        userob.pin = pin_code
        userob.phone = phone
        userob.gender = gender
        userob.dob = dob
        userob.email = email
        userob.photo = fn
        userob.save()
        data = {"task": "success"}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)
    else:
        lid = request.POST['lid']
        Fname = request.POST['Fname']
        Lname = request.POST['Lname']
        dob = request.POST['dob']
        address = request.POST['address']
        gender = request.POST['gender']
        place = request.POST['place']
        post_office = request.POST['post']
        pin_code = request.POST['pin_code']
        phone = request.POST['phone_number']
        email = request.POST['email']
        userob = user_table.objects.get(LOGIN__id=lid)
        userob.first_name = Fname
        userob.last_name = Lname
        userob.address = address
        userob.place = place
        userob.post = post_office
        userob.pin = pin_code
        userob.phone = phone
        userob.gender = gender
        userob.dob = dob
        userob.email = email
        userob.save()
        data = {"task": "success"}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)


def  view_complaints(request):
    lid=request.POST['lid']
    ob = complaints_table.objects.filter(USER__LOGIN__id=lid)
    data = []
    for i in ob:
        row = {"complaints": i.complaints,"date": str(i.date),"photo": i.photo.url, "time": str(i.time),"status": i.replay}
        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)



def  view_support(request):
    ob = support_complains_table.objects.all()
    data = []
    for i in ob:
        row = {"fname": i.USER.first_name ,'lname': i.USER.last_name, "id": i.id,"date": str(i.date),"status": i.COMPLAINTS.replay,"photo": i.COMPLAINTS.photo.url}

        data.append(row)
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)


def  view_status(request):
    lid=request.POST['lid']
    # print(request.POST,"HHHHHHHHHH")
    ob = report_company_table.objects.filter(REQUEST__BRODCAST__ASSIGN_PWD__COMPLAINTS__USER__LOGIN__id=lid)
    data = []
    for i in ob:
        row = {"company": i.REQUEST.COMPANIES.company_name, "id": i.id,"pwd_officer": i.REQUEST.BRODCAST.ASSIGN_PWD.PWD_OFFICERS.officer_name,"status": i.status,"photo": i.photo.url}
        data.append(row)
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)

def  view_other_complaints(request):
    lid=request.POST['lid']
    ob = complaints_table.objects.exclude(USER__LOGIN__id=lid)
    data = []
    for i in ob:
        # try:
        ob1=support_complains_table.objects.filter(COMPLAINTS__id=i.id,USER__LOGIN__id=lid).count()
        print(ob1,"*******")
        obs=support_complains_table.objects.filter(COMPLAINTS__id=i.id).exclude(COMPLAINTS__USER__LOGIN__id=lid).count()
        tot=obs
        row = {'tot':tot,'cnt':ob1,"first_name": i.USER.first_name,"last_name": i.USER.last_name,"complaints": i.complaints,"date": str(i.date),"status": i.replay,'image':i.photo.url,"cid":i.id}
        data.append(row)
    r = json.dumps(data)
    print(r,"===========================")
    return HttpResponse(r)

def sendrating(request):
    lidd=request.POST['lid']
    rating=request.POST['rating']
    review=request.POST['review']
    date = datetime.today()
    ob=rating_table()
    ob.date=date
    ob.rating=rating
    ob.review=review
    ob.USER=user_table.objects.get(LOGIN__id=lidd)
    ob.save()
    data = {"task": "success"}
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)

from rapp.prediction import predict

def add_complaint(request):
    photo = request.FILES['file']
    fs = FileSystemStorage()
    fn = fs.save(photo.name, photo)
    lat=request.POST['lati']
    long=request.POST['longi']
    complaints=request.POST['d']
    lidd=request.POST['lid']

    print("====",fn)
    path="C:\\Users\\AMAL JAHAN\\PycharmProjects\\FINAL_YEAR_PROJECT\\media\\"+fn
    res=predict(path)
    if res==1:
        ob=complaints_table()
        ob.photo=fn
        ob.complaints=complaints
        ob.USER=user_table.objects.get(LOGIN__id=lidd)
        ob.date=datetime.today()
        ob.time=datetime.today()
        ob.lat = lat
        ob.long = long
        ob.replay='pending'
        ob.save()
        calculate_distance(str(ob.id), lat, long)
        data = {"task": "success"}
        r = json.dumps(data)
    else:
        data = {"task": "invalid"}
        r = json.dumps(data)

    print(r)
    return HttpResponse(r)


def sendcomplaints(request):
    lidd=request.POST['lid']
    comments=request.POST['comments']
    date = datetime.today()
    ob=support_complains_table()
    ob.date=date
    ob.comments=comments
    ob.USER=user_table.objects.get(LOGIN__id=lidd)
    ob.save()
    data = {"task": "success"}
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)




def view_user_profail(request):
    lid=request.POST['lid']
    print(request.POST,"HHHHHHHHHH")

    ob = user_table.objects.filter(LOGIN__id=lid)
    data = []
    for i in ob:
        row = {"first_name": i.first_name, "id": i.id, "last_name": i.last_name, "dob":str(i.dob),
               "gender": i.gender, "address": i.address,  "place": i.place,
               "post": i.post, "pin": i.pin,  "phone": i.phone,  "email": i.email, "photo": i.photo.url}
        r = json.dumps(row)
    return HttpResponse(r)

def add_support(request):
    complaints1=request.POST['cid']
    lid=request.POST['lid']
    ob1=support_complains_table.objects.filter(COMPLAINTS__id=complaints1,USER__LOGIN__id=lid)
    if len(ob1)==0:
        ob = support_complains_table()
        ob.COMPLAINTS=complaints_table.objects.get(id=complaints1)
        ob.USER=user_table.objects.get(LOGIN__id=lid)
        ob.date=datetime.today()
        ob.cmnts=1
        ob.save()
        data = {"task": "valid"}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)
    else:
        data = {"task": "invalid"}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)

def viewcomplaintsearch(request):
    dt=request.POST['date']
    lid = request.POST['lid']
    ob = complaints_table.objects.filter(date=dt).exclude(USER__LOGIN__id=lid)
    data = []
    for i in ob:
        # try:
        ob1 = support_complains_table.objects.filter(COMPLAINTS__id=i.id, USER__LOGIN__id=lid).count()
        print(ob1, "*******")
        obs = support_complains_table.objects.filter(COMPLAINTS__id=i.id).exclude(
            COMPLAINTS__USER__LOGIN__id=lid).count()
        tot = obs
        row = {'tot': tot, 'cnt': ob1, "first_name": i.USER.first_name, "last_name": i.USER.last_name,
               "complaints": i.complaints, "date": str(i.date), "status": i.replay, 'image': i.photo.url, "cid": i.id}
        data.append(row)
    r = json.dumps(data)
    print(r, "===========================")
    return HttpResponse(r)

def viewmycomplaintsearch(request):
    dt = request.POST['date']
    lid = request.POST['lid']
    ob = complaints_table.objects.filter(USER__LOGIN__id=lid,date=dt)
    data = []
    for i in ob:
        row = {"complaints": i.complaints, "date": str(i.date), "photo": i.photo.url, "time": str(i.time),
               "status": i.replay}
        data.append(row)
    r = json.dumps(data)
    return HttpResponse(r)

def viewsupportcomplaintsearch(request):
    dt = request.POST['date']
    ob = support_complains_table.objects.filter(date=dt)
    data = []
    for i in ob:
        row = {"fname": i.USER.first_name, 'lname': i.USER.last_name, "id": i.id, "date": str(i.date),
               "status": i.COMPLAINTS.replay, "photo": i.COMPLAINTS.photo.url}

        data.append(row)
    r = json.dumps(data)
    print(r)
    return HttpResponse(r)


import requests
from math import sin, cos, sqrt, atan2, radians
from django.http import JsonResponse
# from .models import Doctor  # Update with your actual model import
import requests

def get_lat_lng(place_name):
    base_url = "https://nominatim.openstreetmap.org/search"
    params = {
        'q': place_name,
        'format': 'json',
    }

    response = requests.get(base_url, params=params)

    if response.status_code == 200:
        data = response.json()

        if data:
            latitude, longitude = float(data[0]['lat']), float(data[0]['lon'])
            return latitude, longitude
    return None


place_name =""
result = get_lat_lng(place_name)

if result:
    print(f"Latitude: {result[0]}, Longitude: {result[1]}")
else:
    print(f"Could not find coordinates for {place_name}")



def calculate_distance(cid,lat,longi):
    try:
        lat1 = float(lat)
        lon1 = float(longi)
    except:
        lat1 = lat1
        lon1 = lon1
    lat1 = radians(lat1)
    lon1 = radians(lon1)
    print(lat1,lon1,"jjjjjjjjjjj")
    ob = pwd_officer_table.objects.all()
    r = []
    for i in ob:
        pl = i.place
        lat2, lon2 = get_lat_lng(pl)
        print(lat2,lon2,"uuuuuuuuuuuuuuuuuuuuuu")
        obb=assign_pwd_table()
        obb.PWD_OFFICERS=pwd_officer_table.objects.get(id=i.id)
        obb.COMPLAINTS=complaints_table.objects.get(id=cid)
        obb.date=datetime.today()
        obb.status='pending'
        obb.save()

        # if lat2 is not None and lon2 is not None:
        #     lat2 = radians(lat2)
        #     lon2 = radians(lon2)
        #
        #     dlon = lon2 - lon1
        #     dlat = lat2 - lat1
        #
        #     a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
        #     a = min(1.0, a)  # Ensure 'a' is not greater than 1 to avoid math domain error
        #     c = 2 * atan2(sqrt(a), sqrt(1 - a))
        #
        #     # Approximate radius of the Earth in kilometers
        #     R = 6373.0
        #     distance = R * c
        #
        #     print(distance, "==================================")
        #
        #     if distance < 1000:
        #         row = {
        #             'name': i.Firstname + i.Lastname,
        #             'image': i.photo.url,
        #             'place': i.place,
        #             'phone': i.Phoneno,
        #             'qualification': i.Qualification,
        #             'exp': i.Exprience,
        #             'email': i.Email,
        #             'gender': i.Gender,
        #             'id': i.id
        #         }
        #         r.append(row)

    # print(r, "hhhhhhhhhhhhhhh")
    # print(len(r), "hhhhhhhhhhhhhhh")
    data = {"task": "success"}
    r = json.dumps(data)
    return HttpResponse(r)
