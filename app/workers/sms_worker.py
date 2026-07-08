def send_sms(notification):
    print("=" * 50)
    print("SMS SENT")
    print(f"To User : {notification.user_id}")
    print(f"Message : {notification.message}")
    print("=" * 50)

    return True