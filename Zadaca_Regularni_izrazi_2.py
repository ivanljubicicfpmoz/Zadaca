import re

unos_mail=input("Unesi e-mail:")
reg_mail="[a-zA-Z]+[a-zA-Z]+@fpmoz.sum.ba$"
rezultat_mail=re.findall(reg_mail,unos_mail)
print(rezultat_mail)

unos_eiuid=input("Unesi eduId:")
reg_eiuid="^[a-zA-Z][a-zA-Z]+[0-9]*@sum.ba$"
rezultat_eiuid=re.findall(reg_eiuid,unos_eiuid)
print(rezultat_eiuid)

if rezultat_mail and rezultat_eiuid:
    print("E-mail i EduId su ispravno upisani!")
