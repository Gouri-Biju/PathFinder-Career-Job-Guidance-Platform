from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
  path('', views.home),
  path('login', views.login_post),
  path('adminhome', views.adminhome),
  path('collegehome', views.collegehome),
  path('guidehome', views.guidehome),

  path('acollege', views.acollege),
  path('acareerguidanceteam', views.acareerguidanceteam),
  path('acourses', views.acourses),
  path('ajobvacancies', views.ajobvacancies),
  path('ajobapplications', views.ajobapplications),
  path('astudents', views.astudents),
  path('aratings', views.aratings),

  path('cedit/<id>', views.cedit),
  path('cdelete/<id>', views.cdelete),

  path('caccept/<id>', views.caccept),
  path('creject/<id>', views.creject),

#College

  path('ccourses', views.ccourse),
  path('editcourse/<id>', views.editcourse),
  path('deletecourse/<id>', views.deletecourse),
  path('cstudents', views.cstudents),
  path('editstudent/<id>', views.editstudent),
  path('deletestudent/<id>', views.deletestudent),
  path('cjobopenings', views.cjobopenings),
  path('cseminars', views.cseminars),
  path('crating', views.crating),
  path('', views.home),  

  #CGTeam
  
  path('regcg', views.regcg),

  path('gseminars', views.gseminars),
  path('editgseminars/<id>', views.editgseminars),
  path('deletegseminars/<id>', views.deletegseminars),

  path('gjobopenings', views.gjobopenings),
  path('editgjobopenings/<id>', views.editgjobopenings),
  path('deletegjobopenings/<id>', views.deletegjobopenings),

  path('gjobapplications', views.gjobapplications),
  path('gratings', views.gratings),
  path('chattostudent', views.chattostudent),
  path('gstudents/<id>', views.gstudents),
  path('messagetostudent/<id>', views.messagetostudent),

  path('gsemreq', views.gsemreq),
  path('gsemaccept/<uid>/<sid>', views.gsemaccept),
  path('gsemreject/<uid>/<sid>', views.gsemreject),


  path('api/userlogin', views.userlogin, name='userlogin'),
  path('api/viewteam', views.viewteam, name='viewteam'),
  path('api/viewjobopening', views.viewjobopening, name='viewjobopening'),
  path('api/apply', views.apply, name='apply'),

  path('api/viewseminar', views.viewseminar, name='viewseminar'),
  path('api/request', views.request, name='request'),

  path('api/viewprofile', views.viewprofile, name='viewprofile'),
  path('api/seminarstatushistory', views.seminarstatushistory, name='seminarstatushistory'),
  path('api/rateteamsubmit', views.rateteam, name='rateteam'),

  path('api/sendchat', views.sendchat, name='sendchat'),
  path('api/ratehistview', views.rateh, name='rateh'),

  path('api/chatview', views.chatview, name='chatview'),
  path('api/jobhis', views.jobhis, name='jobhis'),
  path('api/chatbot', views.chatbot, name='chatbot'),
  # path('', views.home),
  # path('', views.home),
  # path('', views.home),
  # path('', views.home),
  # path('', views.home),


]
