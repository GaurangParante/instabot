from instagrapi import Client

uname = input("Enter your user name: ")
pwd = input("Enter password: ")

cl = Client()
cl.login(uname,pwd)

user_id = cl.user_id_from_username("adipranks")
# cl.user_unfollow(user_id)
# cl.user_follow(user_id)

# image_path = "image_ready.jpg"
# caption = "Test upload via Python"
# cl.photo_upload(image_path, caption)
# print("Image uploaded successfully")

# Send message

# cl.direct_send("Hello bro",["codecipher"])

# print("Message sent")
# write to get info of follower and following list 