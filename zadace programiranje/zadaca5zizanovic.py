import re

mail = input("Unesi e-mail: ")

regex_mail = r"^[a-zA-Z]+\.[a-zA-Z]+@fpmoz\.sum\.ba$"

if re.search(regex_mail, mail):
    print("E-mail je ispravan!")
else:
    print("E-mail nije ispravan!")

eduid = input("Unesi eduID: ")

regex_eduid = r"^[a-zA-Z]+\.[a-zA-Z]+\d*@sum\.ba$"

if re.search(regex_eduid, eduid):
    print("EduID je ispravan!")
else:
    print("EduID nije ispravan!")
