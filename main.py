from instagrapi import Client

cl = Client()
cl.login("gaurang_parante","Gaurang@2299")
user_id = cl.user_id_from_username("adipranks")
cl.user_unfollow(user_id)