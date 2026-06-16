
from django.urls import path


from rapp import views

urlpatterns = [
    path('',views.login,name='login'),
    path('login_code',views.login_code,name='login_code'),


    path('add_officer',views.add_officer,name='add_officer'),
    path('edit_officer',views.edit_officer,name='edit_officer'),
    path('added_officer/<int:id>',views.added_officer,name='added_officer'),
    path('delete_officer/<int:id>',views.delete_officer,name='delete_officer'),
    path('add_officer_code',views.add_officer_code,name='add_officer_code'),
    path('edit_officer_code',views.edit_officer_code,name='edit_officer_code'),
    path('admin_home',views.admin_home,name='admin_home'),
    path('COMPANIES_BLOCK_OR_UNBLOCK',views.COMPANIES_BLOCK_OR_UNBLOCK,name='COMPANIES_BLOCK_OR_UNBLOCK'),
    path('searchcmpnyname',views.searchcmpnyname,name='searchcmpnyname'),
    path('MANAGE_PWD_OFFICERS', views.MANAGE_PWD_OFFICERS, name='MANAGE_PWD_OFFICERS'),
    path('searchpwdofficer', views.searchpwdofficer, name='searchpwdofficer'),
    path('STATUS_AND_VIEW_COMPLAINTS', views.STATUS_AND_VIEW_COMPLAINTS, name='STATUS_AND_VIEW_COMPLAINTS'),
    path('VIEW_REPORT_AND_STATUS', views.VIEW_REPORT_AND_STATUS, name='VIEW_REPORT_AND_STATUS'),
    path('searchreport', views.searchreport, name='searchreport'),
    path('view_report_and_assigned_works_for_company', views.view_report_and_assigned_works_for_company, name='view_report_and_assigned_works_for_company'),
    path('VIEW_COMPANIES_AND_APPROVEOR_OR_REJECT', views.VIEW_COMPANIES_AND_APPROVEOR_OR_REJECT, name='VIEW_COMPANIES_AND_APPROVEOR_OR_REJECT'),
    path('search_cmp_apr_rej', views.search_cmp_apr_rej, name='search_cmp_apr_rej'),
    path('company_reject/<int:id>', views.company_reject, name='company_reject'),
    path('company_accept/<int:id>', views.company_accept, name='company_accept'),
    path('VIEW_RATING', views.VIEW_RATING, name='VIEW_RATING'),
    path('VIEW_complaints_and_accept_or_reject', views.VIEW_complaints_and_accept_or_reject, name='VIEW_complaints_and_accept_or_reject'),
    path('support_complaint/<int:id>', views.support_complaint, name='support_complaint'),
    path('complaint_accept/<int:id>', views.complaint_accept, name='complaint_accept'),
    path('complaint_reject/<int:id>', views.complaint_reject, name='complaint_reject'),
    path('block_com/<int:id>', views.block_com, name='block_com'),
    path('unblock_com/<int:id>', views.unblock_com, name='unblock_com'),
    path('searchcomplaints', views.searchcomplaints, name='searchcomplaints'),
    path('VIEW_RATING_search', views.VIEW_RATING_search, name='VIEW_RATING_search'),


    path('COMPANY_FORM', views.COMPANY_FORM, name='COMPANY_FORM'),
    path('COOMPANY_REGISTRATION', views.COOMPANY_REGISTRATION, name='COOMPANY_REGISTRATION'),
    path('COOMPANY_REGISTRATION_code', views.COOMPANY_REGISTRATION_code, name='COOMPANY_REGISTRATION_code'),
    path('COMPANY_HOME', views.COMPANY_HOME, name='COMPANY_HOME'),
    path('SEND_REQUEST', views.SEND_REQUEST, name='SEND_REQUEST'),
    path('VIEW_REQUEST_STATUS', views.VIEW_REQUEST_STATUS, name='VIEW_REQUEST_STATUS'),
    path('SEND_REPORT/<int:id>', views.SEND_REPORT, name='SEND_REPORT'),
    path('search_requst_status', views.search_requst_status, name='search_requst_status'),
    path('SEND_FINAL_REPORT', views.SEND_FINAL_REPORT, name='SEND_FINAL_REPORT'),
    path('update_profile', views.update_profile, name='update_profile'),
    path('update_pro', views.update_pro, name='update_pro'),


    path('VIEW_WORK_OR_BROADCAST', views.VIEW_WORK_OR_BROADCAST, name='VIEW_WORK_OR_BROADCAST'),
    path('search_work_brocast', views.search_work_brocast, name='search_work_brocast'),
    path('WORK_STATUS', views.WORK_STATUS, name='WORK_STATUS'),
    path('search_work_status', views.search_work_status, name='search_work_status'),
    path('send_interest_for_work/<int:id>', views.send_interest_for_work, name='send_interest_for_work'),
    path('interested_for_work/<int:id>', views.interested_for_work, name='interested_for_work'),
    path('send_interest_to_pwd', views.send_interest_to_pwd, name='send_interest_to_pwd'),
    path('VIEW_RATING3', views.VIEW_RATING3, name='VIEW_RATING3'),
    path('VIEW_OFF_RATING3_SEARCH', views.VIEW_OFF_RATING3_SEARCH, name='VIEW_OFF_RATING3_SEARCH'),


    path('PWD_HOME', views.PWD_HOME, name='PWD_HOME'),
    path('searchVIEWBROADCASTSTATUS', views.searchVIEWBROADCASTSTATUS, name='searchVIEWBROADCASTSTATUS'),
    path('SUPPORT_COMPLAINTS/<int:id>', views.SUPPORT_COMPLAINTS, name='SUPPORT_COMPLAINTS'),
    path('VIEW_AND_SEND_REPORT', views.VIEW_AND_SEND_REPORT, name='VIEW_AND_SEND_REPORT'),
    path('VIEW_ASSIGNED_WORK_FOR_COMPAPNY', views.VIEW_ASSIGNED_WORK_FOR_COMPAPNY, name='VIEW_ASSIGNED_WORK_FOR_COMPAPNY'),
    path('search_VIEW_assignwork_company', views.search_VIEW_assignwork_company, name='search_VIEW_assignwork_company'),
    path('VIEWBROADCASTSTATUS', views.VIEWBROADCASTSTATUS, name='VIEWBROADCASTSTATUS'),
    path('VIEW_COMPANY_REPORT/<int:id>', views.VIEW_COMPANY_REPORT, name='VIEW_COMPANY_REPORT'),
    path('VIEW_COMPANY_REPORT/search_VIEW_company_report', views.search_VIEW_company_report, name='search_VIEW_company_report'),
    path('VIEWCOMPANYREQUEST', views.VIEWCOMPANYREQUEST, name='VIEWCOMPANYREQUEST'),
    path('VIEW_complaints_and_send_to_admin', views.VIEW_complaints_and_send_to_admin, name='VIEW_complaints_and_send_to_admin'),
    path('VIEW_RATING2', views.VIEW_RATING2, name='VIEW_RATING2'),
    path('VIEW_OFF_RATING2_SEARCH', views.VIEW_OFF_RATING2_SEARCH, name='VIEW_OFF_RATING2_SEARCH'),
    path('send_to_admin/<int:id>', views.send_to_admin, name='send_to_admin'),
    path('deletedcompl/<int:id>', views.deletedcompl, name='deletedcompl'),
    path('broadcast/<int:id>', views.broadcast, name='broadcast'),
    path('sendreport_to_admin/<int:id>', views.sendreport_to_admin, name='sendreport_to_admin'),
    path('acceptrequest/<int:id>', views.acceptrequest, name='acceptrequest'),
    path('rejectrequest/<int:id>', views.rejectrequest, name='rejectrequest'),
    path('VIEWNOTIFICATION', views.VIEWNOTIFICATION, name='VIEWNOTIFICATION'),
    path('UPDATE_REPORT/<int:id>', views.UPDATE_REPORT, name='UPDATE_REPORT'),
    path('SEND_UPDATE_REPORT', views.SEND_UPDATE_REPORT, name='SEND_UPDATE_REPORT'),
    path('VIEW_REQUEST_ASSIGN_COMPLAINTS_TO_COMPANIES_OR_BROADCAST', views.VIEW_REQUEST_ASSIGN_COMPLAINTS_TO_COMPANIES_OR_BROADCAST, name='VIEW_REQUEST_ASSIGN_COMPLAINTS_TO_COMPANIES_OR_BROADCAST'),
    path('search_VIEW_complaints_and_send_to_admin', views.search_VIEW_complaints_and_send_to_admin, name='search_VIEW_complaints_and_send_to_admin'),
    path('send_not_interest_for_work/<int:id>', views.send_not_interest_for_work, name='send_not_interest_for_work'),











    path('andr_logincode', views.andr_logincode, name='andr_logincode'),
    path('andr_registration', views.andr_registration, name='andr_registration'),
    path('usr_profile', views.usr_profile, name='usr_profile'),
    path('view_complaints', views.view_complaints, name='view_complaints'),
    path('view_support', views.view_support, name='view_support'),
    path('view_status', views.view_status, name='view_status'),
    path('view_other_complaints', views.view_other_complaints, name='view_other_complaints'),
    path('sendrating', views.sendrating, name='sendrating'),
    path('add_complaint', views.add_complaint, name='add_complaint'),
    path('sendcomplaints', views.sendcomplaints, name='sendcomplaints'),
    path('view_user_profail', views.view_user_profail, name='view_user_profail'),
    path('add_support', views.add_support, name='add_support'),
    path('viewcomplaintsearch', views.viewcomplaintsearch, name='viewcomplaintsearch'),
    path('viewmycomplaintsearch', views.viewmycomplaintsearch, name='viewmycomplaintsearch'),
    path('viewsupportcomplaintsearch', views.viewsupportcomplaintsearch, name='viewsupportcomplaintsearch'),









]
