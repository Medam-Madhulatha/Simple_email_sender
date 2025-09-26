#import modules
import singleEmailSender
import bulkEmailSender


#main
if __name__=="__main__":
    print("Welcome to the email sender")
    choice=int(input("Select your email send type\n " \
    "1.Single email send: \n 2. Bulk email send:"))
    subject=input("Enter Subject of an email:")
    body=input("Enter body of an email:")
    if choice==1:
        email=input("Enter email:")
        singleEmailSender.single_email_send(
            emails=email,
            subject=subject,
            body=body
        )
    elif choice==2:
        emails=input("Enter email separated by comma:").split(",")
        bulkEmailSender.bulk_email_send(
            emails=emails,
            subject=subject,
            body=body
        )
    else:
        print("Selected either 1 or 2:")
    


