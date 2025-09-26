import smtplib#simple mail transfer protocal
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

#sender details
SENDER_EMAIL="medammalyadri@gmail.com"
PASSKEY="zeal cjnq tdvg myqd"
#configuration
SMTP_SERVER="smtp.gmail.com"
SMTP_PORT=587

#single email sender function definition
def single_email_send(to_email:str, subject:str, body:str):
    msg=MIMEMultipart()
    msg['To']=to_email
    msg['From']=SENDER_EMAIL
    msg['Subject']=subject
    msg.attach(MIMEText(body,'plain'))

    #create server
    try:
        server=smtplib.SMTP(SMTP_SERVER,SMTP_PORT)
        server.starttls() #server starts securely
        server.login(SENDER_EMAIL,PASSKEY)#login to server
        server.sendmail(SENDER_EMAIL,to_email,msg.as_string())#sending email
        server.quit()#close server
        print("Successfully email sent to {to_email}")
    except Exception as e:
        print(f"Sending email is failed to {to_email},error:{e}")


