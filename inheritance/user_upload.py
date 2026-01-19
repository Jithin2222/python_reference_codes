

# class User:
#     def __init__(self, post = 'post', story = 'story'):
#         self.post = post
#         self.story = story
    
# class Facebook(User):
#     def upload(self, picture = 'cameraroll.jpg', video='travel.mp4'):
#         print('FACEBOOK')
#         print('='*50)
#         print(f"The user uploaded a {picture} as a {self.post}")
#         print(f"The User uploaded a {video} as a {self.story}")
    
# class Instagram(User):
#     def upload(self, picture = 'cameraroll.jpg', video = 'travel.mp4'):
#         print("INSTAGRAM")
#         print("="*50)
#         print(f"The User uploaded a {picture} as a {self.post}")
#         print(f"The User uploaded a {video} as {self.story}")


# def user_uploaded(user):
#     user.upload()

# fb = Facebook()
# ig = Instagram()

# user_uploaded(fb)
# user_uploaded(ig)


# Using *args for pic and vid and multiple elements for uploading


class User:
    def __init__(self, post='post', story='story'):
        self.post = post
        self.story = story
    
class Facebook(User):
    def upload(self, *media):
        print('FACEBOOK')
        print('='*50)
        if media:
            print(f"The user uploaded {', '.join(media)} as {self.post}")
        else:
            print("No media uploaded")
    
class Instagram(User):
    def upload(self, *media):
        print("INSTAGRAM")
        print("="*50)
        if media:
            print(f"The User uploaded {', '.join(media)} as {self.post}")
        else:
            print("No media uploaded")


def user_uploaded(user, *content):
    user.upload(*content)

fb = Facebook()
ig = Instagram()

user_uploaded(fb, 'selfie.jpg', 'status.mp4')
user_uploaded(fb, 'selfie.jpg', 'status.mp4', 'vid_edit.mp4')

user_uploaded(ig)

