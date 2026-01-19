
class TVRemote:
    def __init__(self):
        self.__volume = 10  # private attribute
        self.__channel = 1  # private attribute
        self.__is_on = False  # private attribute

    def power_button(self):  # public method
        if self.__is_on:
            self.__is_on = False
            print("TV Turned Off")
        else:
            self.__is_on = True
            print("TV turned ON")

    def volume_up(self):  # public method
        if self.__is_on:
            self.__volume += 1
            print(f"Volume : {self.__volume}")
        else:
            print('TV is off! Turn it on first')

    def volume_down(self):  # public method
        if self.__is_on and self.__volume > 0:
            self.__volume -= 1
            print(f"Volume : {self.__volume}")
        else:
            print('Tv is off or volume is already 0')
    
    def channel_change(self, channel):  # public method
        if self.__is_on:
            self.__channel = channel
            print(f"Channel changed to {channel}")
        else:
            print('TV is off! Turn it on first')

    def show_status(self):  # public method
        status = "ON" if self.__is_on else "OFF"
        print(f"Status : {status}, Channel : {self.__channel}, Volume : {self.__volume}")

print('-----TV STATUS-----')
my_remote = TVRemote()
my_remote.power_button()
my_remote.volume_up()
my_remote.volume_down()
my_remote.channel_change(5)
my_remote.show_status()




