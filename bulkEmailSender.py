#import single email sender
import bulkEmailSender


#bulk email sender
def bulk_email_send(emails:list[str],subject:str,body:str):
    for email in emails:
        bulkEmailSender.bulk_email_send(
            emails=emails,
            subject=subject,
            body=body
        )