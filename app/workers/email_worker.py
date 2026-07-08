def send_email(notification):
    print("=" * 50)
    print("EMAIL SENT")
    print(f"To User : {notification.user_id}")
    print(f"Title   : {notification.title}")
    print(f"Message : {notification.message}")
    print("=" * 50)

    return True