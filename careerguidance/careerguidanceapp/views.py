from datetime import datetime
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.db.models import Q

from . models import CareerGuidance, Chat, Course, Institute, JobApplication, Rating, Seminar, SeminarRequest, Student, Vacancy
from django.contrib.auth.models import User ,Group 
from django.contrib.auth import authenticate, login, logout

from careerguidanceapp.Geminiapi import generate_gemini_response

from django.contrib.auth.hashers import check_password, make_password


# Create your views here.
def home(request):
    return render(request, 'index.html')

def adminhome(request):
    return render(request, 'Admin/home.html')

def collegehome(request):
    return render(request, 'College/home.html')

def guidehome(request):
    return render(request, 'Guide/home.html')

def login_post(request):
 if 'submit' in request.POST:
    u=request.POST['username']
    p=request.POST['password']
    try:    
        #M
        o=authenticate(request, username=u, password=p)
        #M
        login(request,o)
        # MM
        print(o,u,p,o.groups)
        if o.groups.filter(name='Admin').exists():
            print('iiiiiiiiiiiiiiiiiiiiiiiii')
            return HttpResponse("<script>alert('Logged in as admin');window.location='/adminhome';</script>")
        elif o.groups.filter(name='Career_guidance_team').exists():
            request.session['glid']=o.id
            g=CareerGuidance.objects.get(login=o.id)
            request.session['gid']=g.id
            if g.status == 'accepted':
                return HttpResponse("<script>alert('Logged in as Career Guided Team');window.location='/guidehome';</script>")
            else:
                return HttpResponse("<script>alert('Sorry, you are not yet eligible to log  in');window.location='/login';</script>")
    
        elif o.groups.filter(name='Institute').exists():
            request.session['clid']=o.id
            c=Institute.objects.get(login=o.id)
            request.session['cid']=c.id
            return HttpResponse("<script>alert('Logged in as college');window.location='/collegehome';</script>")
    except:
        return HttpResponse("<script>alert('Invalid username and password');window.location='/login';</script>")
   
 return render(request, 'login.html')

#manage

def acollege(request):
    q=Institute.objects.all()
    if 'submit' in request.POST:
        name = request.POST.get('name')
        inst_type = request.POST.get('type')
        place = request.POST.get('place')
        pincode = request.POST.get('pincode')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        uname = request.POST.get('uname')
        pwd = request.POST.get('pwd')
        l=User.objects.create(username=uname, password=make_password(pwd))
        l.groups.add(Group.objects.get(name='Institute'))
        o=Institute(name=name,type=inst_type,place=place,pincode=pincode,phone=phone,email=email,login=l)
        o.save()
        return HttpResponse("<script>alert('College Added Successfully');window.location='/acollege';</script>")

    return render(request, 'Admin/college.html',{'o':q})

def cedit(request,id):
    q=Institute.objects.all()
    z=Institute.objects.get(id=id)
    if 'edit' in request.POST:
        z.name = request.POST.get('name')
        z.inst_type = request.POST.get('type')
        z.place = request.POST.get('place')
        z.pincode = request.POST.get('pincode')
        z.phone = request.POST.get('phone')
        z.email = request.POST.get('email')
        z.save()
        return HttpResponse("<script>alert('College Edited Successfully');window.location='/acollege';</script>")
    return render(request, 'Admin/college.html',{'o':q, 'z':z})

def cdelete(request,id):
    z=Institute.objects.get(id=id)
    z.delete()
    return HttpResponse("<script>alert('College deleted Successfully');window.location='/acollege';</script>")

def acareerguidanceteam(request):
    o=CareerGuidance.objects.all()
    return render(request, 'Admin/cg.html',{'o':o})

def acourses(request):
    o=Course.objects.all()
    return render(request, 'Admin/courses.html',{'o':o})

def ajobvacancies(request):
    o=Vacancy.objects.all()
    return render(request, 'Admin/jobvacancies.html',{'o':o})

def ajobapplications(request):
    o=JobApplication.objects.all()
    return render(request, 'Admin/jobapplication.html',{'o':o})

def astudents(request):
    o=Student.objects.all()
    return render(request, 'Admin/student.html',{'o':o})

def aratings(request):
    o=Rating.objects.all()
    return render(request, 'Admin/ratings.html',{'o':o})


def caccept(request,id):
    z=CareerGuidance.objects.get(id=id)
    z.status='accepted'
    z.save()
    return HttpResponse("<script>alert('Guidence Team accepted Successfully');window.location='/acareerguidanceteam';</script>")

def creject(request,id):
    z=CareerGuidance.objects.get(id=id)
    z.status='rejected'
    z.save()
    return HttpResponse("<script>alert('Rejected the Guidence Team');window.location='/acareerguidanceteam';</script>")

#College

def ccourse(request):
    o=Course.objects.all()
    if 'submit' in request.POST:
        cid=request.session.get('cid')
        cn = request.POST.get('cn')
        d = request.POST.get('d')
        c= Course(course_name=cn,description=d,institute_id=cid)
        c.save()
        return HttpResponse("<script>alert('Course added successfully');window.location='/ccourses';</script>")

    return render(request, 'College/courses.html',{'o':o})

def editcourse(request,id):
    z=Course.objects.get(id=id)
    o=Course.objects.all()
    if 'edit' in request.POST:
        z=Course.objects.get(id=id)
        cid=request.session.get('cid')
        z.course_name = request.POST.get('cn')
        z.description = request.POST.get('d')
        z.save()
        return HttpResponse("<script>alert('Course edited successfully');window.location='/ccourses';</script>")
    return render(request, 'College/courses.html',{'o':o,'z':z})

def deletecourse(request,id):
    z=Course.objects.get(id=id)
    z.delete()
    return HttpResponse("<script>alert('Course deleted successfully');window.location='/ccourses';</script>")

def cstudents(request):
    o=Student.objects.all()
    q=Course.objects.all()
    if 'submit' in request.POST:
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        house_name = request.POST.get('house_name')
        place = request.POST.get('place')
        pincode = request.POST.get('pincode')
        course_id = request.POST.get('course_id')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        uname = request.POST.get('uname')
        pwd = request.POST.get('pwd')
        uname = request.POST.get('uname')
        pwd = request.POST.get('pwd')
        l=User.objects.create(username=uname,password=make_password(pwd))
        l.groups.add(Group.objects.get(name='Student'))
        s=Student(first_name=first_name,
            last_name=last_name,
            house_name=house_name,
            place=place,
            pincode=pincode,
            course_id=course_id,
            phone=phone,
            email=email,
            login=l)
        s.save()
        return HttpResponse("<script>alert('Student added successfully');window.location='/cstudents';</script>")

    return render(request, 'College/students.html',{'o':o, 'c':q})

def editstudent(request,id):
    z=Student.objects.get(id=id)
    o=Student.objects.all()
    q=Course.objects.all()
    if 'edit' in request.POST:
        z.first_name = request.POST.get('first_name')
        z.last_name = request.POST.get('last_name')
        z.house_name = request.POST.get('house_name')
        z.place = request.POST.get('place')
        z.pincode = request.POST.get('pincode')
        z.course_id = request.POST.get('course_id')
        z.phone = request.POST.get('phone')
        z.email = request.POST.get('email')
        z.save()
        return HttpResponse("<script>alert('Student details edited successfully');window.location='/cstudents';</script>")

    return render(request, 'College/students.html',{'o':o, 'c':q,'z':z})


def deletestudent(request,id):
    z=Student.objects.get(id=id)
    z.delete()
    return HttpResponse("<script>alert('Student deleted successfully');window.location='/cstudents';</script>")

def cjobopenings(request):
    o=Vacancy.objects.all()
    return render(request, 'College/jobopenings.html',{'o':o})

def cseminars(request):
    o=Seminar.objects.all()
    return render(request, 'College/seminars.html',{'o':o})

def crating(request):
    o=Rating.objects.all()
    return render(request, 'College/ratings.html',{'o':o})

def regcg(request):
    if 'submit' in request.POST:
        team_name = request.POST.get('team_name')
        office_place = request.POST.get('office_place')
        land_mark = request.POST.get('land_mark')
        pincode = request.POST.get('pincode')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        uname = request.POST.get('uname')
        pwd = request.POST.get('pwd')
        print(uname, pwd)
        #M
        l=User.objects.create(username=uname, password=make_password(pwd))
        #M
        l.groups.add(Group.objects.get(name='Career_guidance_team')) 

        c=CareerGuidance(
            team_name=team_name,
            office_place=office_place,
            land_mark=land_mark,
            pincode=pincode,
            phone=phone,
            email=email,
            status='pending',
            login=l
        )
        c.save()
        return HttpResponse("<script>alert('Career Guidence Team Registration Completed Successfully');window.location='/login';</script>")

    return render(request, 'Guide/reg.html')

#--------------------------------
def gseminars(request):
    q=Seminar.objects.all()
    if 'submit' in request.POST:
        career_guidance_id = request.session.get('gid')
        title = request.POST.get('title')
        description = request.POST.get('description')
        venue = request.POST.get('venue')
        event_date_time = request.POST.get('event_date_time')
        date_time = request.POST.get('date_time')
        status = request.POST.get('status')
        s=Seminar(
            career_guidance_id=career_guidance_id,
            title=title,
            description=description,
            venue=venue,
            event_date_time=event_date_time,
            date_time=date_time,
            status=status,
        )
        s.save()
        return HttpResponse("<script>alert('Seminar details Added Successfully');window.location='/gseminars';</script>")

    return render(request, 'Guide/seminars.html',{'o':q})

def editgseminars(request,id):
    q=Seminar.objects.all()
    z=Seminar.objects.get(id=id)
    if 'edit' in request.POST:
        z.title = request.  POST.get('title')
        z.description = request.POST.get('description')
        z.venue = request.POST.get('venue')
        z.event_date_time = request.POST.get('event_date_time')
        z.date_time = datetime.now()
        z.status = request.POST.get('status')
        z.save()
        return HttpResponse("<script>alert('Seminar details Edited Successfully');window.location='/gseminars';</script>")
    return render(request, 'Guide/seminars.html',{'o':q, 'z':z})

def deletegseminars(request,id):
    z=Seminar.objects.get(id=id)
    z.delete()
    return HttpResponse("<script>alert('Seminar deleted Successfully');window.location='/gseminars';</script>")

#--------------------------------

def gjobopenings(request):
    q=Vacancy.objects.all()
    if 'submit' in request.POST:
        company_name = request.POST.get('company_name')
        post = request.POST.get('post')
        vacancy_count = request.POST.get('vacancy_count')
        date_time = datetime.now()
        status = request.POST.get('status')

        v=Vacancy(
            company_name=company_name,
            post=post,
            vacancy_count=vacancy_count,
            date_time=date_time,
            career_guidance_id=request.session['gid'],
            status=status)
        v.save()
        return HttpResponse("<script>alert('Job Opening details Added Successfully');window.location='/gjobopenings';</script>")

    return render(request, 'Guide/jobopenings.html',{'o':q})

def editgjobopenings(request,id):
    q=Vacancy.objects.all()
    z=Vacancy.objects.get(id=id)
    if 'edit' in request.POST:
        z.company_name = request.POST.get('company_name')
        z.post = request.POST.get('post')
        z.vacancy_count = request.POST.get('vacancy_count')
        z.date_time = datetime.now()
        z.status = request.POST.get('status')
        z.save()
        return HttpResponse("<script>alert('Job Opening details Edited Successfully');window.location='/gjobopenings';</script>")
    return render(request, 'Guide/jobopenings.html',{'o':q, 'z':z})

def deletegjobopenings(request,id):
    z=Vacancy.objects.get(id=id)
    z.delete()
    return HttpResponse("<script>alert('Job Opening deleted Successfully');window.location='/gjobopenings';</script>")

def gjobapplications(request):
    o=JobApplication.objects.all()
    return render(request, 'Guide/jobapplications.html',{'o':o})

def gstudents(request,id):
    o=Student.objects.get(id=id)
    return render(request, 'Guide/sdetails.html',{'i':o})

def gratings(request):
    o=Rating.objects.filter(career_guidance_id=request.session.get('gid'))
    return render(request, 'Guide/ratings.html',{'o':o})

def messagetostudent(request,id):
    sid=request.session['glid']
    a=Student.objects.get(id=id)
    m=a.login_id
    c=Chat.objects.filter(Q(sender_id=sid,receiver_id=m)|Q(sender_id=m,receiver_id=sid))
    print(sid,m,"iiiiiiiiiiiiiiiiiiiiiiiiiiii")
    if 'submit' in request.POST:
        c=request.POST['message']
        q=Chat(message=c, sender_id=sid, sender_type='cg', receiver_id=m, receiver_type='s', date_time=datetime.now())
        q.save()

    return render(request, 'Guide/chat.html',{'c':c})

def chattostudent(request):
    o=Student.objects.all()
    return render(request, 'Guide/chattostudent.html',{'o':o})

# def userlogin(request):
#         uname= request.POST.get('uname')
#         pwd=request.POST.get('pwd')
#         print(uname,pwd)
#         o=Login.objects.get(username=uname, password=pwd)
#         print(o)
#         response = {
#                 'status':'success',
#                 'message': 'Logged in successfully',
#             }

#         return JsonResponse(response)
def userlogin(request):
    uname= request.POST.get('uname')
    pwd=request.POST.get('pwd')
    print(uname,pwd)
    try:
        o=authenticate(request,username=uname, password=pwd)
        login(request,o)
        if o.groups.filter(name='Student').exists():
            u=Student.objects.get(login=o.id)
            response = {
                'status':'success',
                'message': 'Logged in successfully',
                'lid':o.id,
                'uid':u.id,
            }
        else:
            response = {
                'status':'error',
                'message': 'Enter your student login credentials',
            }
    except:
        response = {
                'status':'error',
                'message': 'Enter your valid login credentials',
            }
    print(response)
    return JsonResponse(response)

def viewprofile(request):
    uid=request.POST.get('uid')
    u=Student.objects.get(id=uid)
    data={
        'un':u.login.username,
        'pwd':u.login.password,
        'fn':u.first_name,
        'ln':u.last_name,
        'hn':u.house_name,
        'place':u.place,
        'pin':u.pincode,
        'phn':u.phone,
        'e':u.email,
        'cn':u.course.course_name,
    }
    return JsonResponse({'data':data})

def viewteam(request):
    data=[]
    t=CareerGuidance.objects.all()
    for i in t:
        data.append({
            'id':i.pk,
            'tn':i.team_name,
            'op':i.office_place,
            'l':i.land_mark,
            'p':i.pincode,
            'ph':i.phone,
            'e':i.email,
        })
    response={
        'data':data,
        'status':'success',
    }
    print(response)
    return JsonResponse(response)

def viewjobopening(request):
    uid=request.POST.get('uid')
    data=[]
    j=JobApplication.objects.filter(student_id=uid)
    q=j.values_list('vacancy_id',flat=True)
    v=Vacancy.objects.all().exclude(id__in=q)
    for i in v:
        data.append({
            'id':i.pk,
            'cn': i.company_name,
            'p':i.post,
            'vc':i.vacancy_count,
            'd':i.date_time,
            'st':i.status,
            'cgn':i.career_guidance.team_name,
        })
    response={
        'status':'success',
        'data':data,
    }
    return JsonResponse(response)

def apply(request):
    jid=request.POST.get('jid')
    uid=request.POST.get('sid')
    print(uid, 'iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii')
    j=JobApplication(date_time=datetime.now(), student_id=uid, vacancy_id=jid)
    j.save()
    response={
        'status':'success',
    }
    return JsonResponse(response)

def viewseminar(request):
    s=Seminar.objects.all()
    data=[]
    for i in s:
        data.append({
            'id':i.pk,
            't':i.title,
            'des':i.description,
            'v':i.venue,
            'ed':i.event_date_time,
            'd':i.date_time,
            's':i.status,
            'cg':i.career_guidance.team_name,
        })
    response={
        'status':'success',
        'data':data,
    }
    return JsonResponse(response)

def request(request):
    semid=request.POST.get('semid')
    uid=request.POST.get('sid')
    j=SeminarRequest(status='requested', date_time=datetime.now(), seminar_id=semid, student_id =uid)
    j.save()
    response={
        'status':'success',
    }
    return JsonResponse(response)

def seminarstatushistory(request):
    data=[]
    uid=request.POST.get('uid')
    z=SeminarRequest.objects.filter(student_id=uid)
    for i in z:
        data.append({
            'tid':i.seminar.id,
            't':i.seminar.title,
            'des':i.seminar.description,
            'v':i.seminar.venue,
            'ed':i.seminar.event_date_time,
            'd':i.date_time,
            's':i.status,
            'cg':i.seminar.career_guidance.team_name,
        })
    response={
        'status':'success',
        'data':data,
    }
    print(data)

    return JsonResponse(response)

def rateteam(request):
    uid=request.POST.get('uid')
    tid=request.POST.get('tid')
    r=request.POST.get('r')
    re=request.POST.get('re')

    q= Rating(rate = r, review = re,date_time = datetime.now(), career_guidance_id=tid, student_id=uid)
    q.save()
    response={
        'status':'success',
        'message': 'Rating submited succesfully',
    }
    return JsonResponse(response)

def chatview(request):
    c= CareerGuidance.objects.all()
    data=[]
    for i in c:
        data.append({
            'id':i.pk,
            'n':i.team_name,
            'p':i.office_place,
        })
    response={
        'status':'success',
        'data':data,
    }
    return JsonResponse(response)

def sendchat(request):
    ud=request.POST.get('uid')
    u= Student.objects.get(id=ud)
    uid = u.login_id
    td=request.POST.get('tid')
    t= CareerGuidance.objects.get(id=td)
    tid = t.login_id
    m=request.POST.get('m')   
    # c=Chat.objects.filter(Q(sender_id=uid,receiver_id=m)|Q(sender_id=m,receiver_id=sid))
    q=Chat(message=m, sender_id=uid, sender_type='s', receiver_id=tid, receiver_type='cg', date_time=datetime.now())
    q.save()
    response={
        'status':'success',
    }
    return JsonResponse(response)

def rateh(request):
    uid=request.POST.get('uid')
    tid=request.POST.get('tid')

    s=Rating.objects.filter(career_guidance_id=tid, student_id=uid)
    data=[]
    for i in s:
        data.append({
            'r':i.rate,
            're':i.review,
            'date':i.date_time,
        })

    response={
        'd':data
    }
    return JsonResponse(response)


def semreq(request):
    uid=request.POST.get('uid')
    sid=request.POST.get('sid')

    s=SeminarRequest.objects.get(seminar_id=sid,student_id=uid)
    s.status
    response={
    }
    return JsonResponse(response)

def gsemreq(request):
    q=SeminarRequest.objects.all()
    return render(request, 'Guide/seminarrequest.html',{'o':q})


def gsemaccept(request,uid,sid):
    s=SeminarRequest.objects.get(seminar_id=sid,student_id=uid)
    s.status = 'accepted'
    s.save()
    return HttpResponse("<script>alert('Seminar request accepted');window.location='/gsemreq';</script>")


def gsemreject(request,uid,sid):
    s=SeminarRequest.objects.get(seminar_id=sid,student_id=uid)
    s.status = 'rejected'
    s.save()
    return HttpResponse("<script>alert('Seminar request rejected');window.location='/gsemreq';</script>")


def jobhis(request):
    uid=request.POST.get('uid')
    j=JobApplication.objects.filter(student_id=uid)
    data=[]
    for i in j:
        data.append({
            'cn':i.vacancy.company_name,
            'p':i.vacancy.post,
            'js':i.vacancy.status,
            'cg':i.vacancy.career_guidance.team_name,
            'a':i.date_time,
        })
        response={
            'data':data
        }
    return JsonResponse(response)


def chatbot(request):
    chat=request.POST['chat']
    gemini_response = generate_gemini_response(chat)
    data=gemini_response
    print(data)
    response={
            'data':data
        }
    return JsonResponse(response)
