def send_push(notification):
    print("=" * 50)
    print("PUSH SENT")
    print(f"To User : {notification.user_id}")
    print(f"Title   : {notification.title}")
    print(f"Message : {notification.message}")
    print("=" * 50)

    return True