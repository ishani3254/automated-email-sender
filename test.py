import smtplib

server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login('aditya.shevate963@gmail.com', 'czqsvqpuxodxyfrr')
print('SUCCESS - Login worked!')
server.quit()