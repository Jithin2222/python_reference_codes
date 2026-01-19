

# Mulitple Inheritance

class PictureUpload:
    def pictureUpload(self, username, picname):
        print(f"The picture {picname} from {username} uploaded successfully!")

class ReelUpload:
    def reelUpload(self, username, reelname):
        print(f"The Reel named as {reelname} from {username} successfully!")

class Instagram(ReelUpload, PictureUpload):
    def user(self, username, postowner, reaction):
        print(f"The user {username} logged in successfully!")
        print("______STATUS______")
        print(f"Owned by {postowner} and like count {reaction}")

user_details = Instagram()
user_details.user('kevin', 'meta', '100k')
user_details.pictureUpload('Kevin', 'sports_car.jpg')
user_details.reelUpload('Kevin', 'Bike_edit.mp4')







