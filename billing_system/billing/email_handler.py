import smtplib
from email.mime.text import MIMEText

from .email_content import CONTENT

# Email credentials
EMAIL_USER = "noreplay.billingsystem@gmail.com"
EMAIL_PASS = "gteysiejufuufwfz"  # from Google App Passwords


def _send_mail(subject, email_content, reciever):
    msg = MIMEText(email_content, 'html')
    msg["Subject"] = subject
    msg["From"] = EMAIL_USER
    msg["To"] = reciever

    # Send email via Gmail SMTP
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()  # Encrypt the connection
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, [reciever], msg.as_string())

    print("Email sent successfully!")


def prepare_mail(response):
    subject = "Invoice for Your Recent Purchase"
    email_id = response['email_id']
    rows = ""
    li = ""
    for it in response['items_obj']:
        rows += f"""  <tr>
            <td> {it['product_id']} </td>
            <td> {it['product_name']}</td>
            <td> {it['unit_price']}</td>
            <td> {it['qty']} </td>
            <td> {it['total_price_without_tax']} </td>
            <td> {it['tax']} </td>
            <td> {it['tax_amount']} </td>
            <td> {it['total_price_item']} </td>
          </tr> """
    
    for k, v in response['change_given'].items():
        li += f"<li>₹{k} x {v}</li>"
    
    response.update({'rows': rows, 'li': li})
    mail_body = CONTENT.format_map(response)


    _send_mail(subject, mail_body, email_id)
