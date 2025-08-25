import smtplib

sender_email = "abderrahim.nfl@gmail.com"
receiver_email = "destination-email@gmail.com"
password = "clas mycz lqxg yumt"  # Utilisez le mot de passe d'application généré

message = """\
Subject: Test Email

This is a test email sent from Python."""

try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender_email, password)
    server.sendmail(sender_email, receiver_email, message)
    print("Email sent successfully")
except Exception as e:
    print(f"Error: {e}")
finally:
    server.quit()