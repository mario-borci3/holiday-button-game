from PIL import Image
import customtkinter as ctk
import random
import os
import sys

def resource_path(relative_path):
	try:
		base_path = sys._MEIPASS  # PyInstaller one-file temp folder
	except Exception:
		base_path = os.path.abspath(".")

	return os.path.join(base_path, relative_path)

count = 0
ecount = 0
final_popup = None
restart_button = None
labelmessage = None
labelc = None
holidaym = None

def decider(event=None):						#function that decides what next function to call
	global ecount							#uses global variables
	global count

	if ecount > 59 and ecount < 75:
		count_decrease()
	elif ecount > 123 and ecount < 143:
		count_stall()
	else:
		count_increase()

	check_events()							#check events at the end to display popups and sounds

def count_increase(event=None):						#function that increases the counter by 1 and displays the count in window
	global ecount							#uses global variables
	global count

	ecount = ecount+1
	count = count+1
	
	labelc.configure(text=f"Count: {count}")			#display count
#	print(f"count is: {count}")					#print counts in terminal
#	print(f"ecount is: {ecount}")

def count_decrease(event=None):						#function that increases the counter by 1 and displays the count in window
	global ecount							#uses global variables
	global count

	ecount = ecount+1
	count = count-1
	
	labelc.configure(text=f"Count: {count}")			#display count
#	print(f"count is: {count}")					#print counts in terminal
#	print(f"ecount is: {ecount}")

def count_stall(event=None):						#function that only increases ecounter and stalls regular counter
	global ecount							#uses global variables
	global count

	ecount = ecount+1
	count = count+0

	labelc.configure(text=f"Count: {count}")			#display count
#	print(f"count is: {count}")					#print counts in terminal
#	print(f"ecount is: {ecount}")

def check_events(event=None):						#checks for special numbers that should cause popups or sounds
	global labelmessage
	if ecount == 21:
		spawn_popup(popup_img1, x=150, y=400, duration=2200)
	if ecount == 61:
		spawn_popup(popup_img2, x=440, y=220, duration=3000)
		spawn_popup(popup_img3, x=10, y=120, duration=3000)
	if ecount == 75:
		spawn_popup(popup_img4, x=14, y=120, duration=2200)
	if ecount == 127:
		spawn_popup(popup_img5, x=0, y=300, duration=3600)
	if ecount == 133:
		spawn_popup(popup_img6, x=390, y=380, duration=2000)
	if ecount == 40:							# at 150 it gives the hint, ecount should be 158
		labelmessage = ctk.CTkLabel(app, 				# 
		text='At 100 you get a prize!', 
		font=("Arial", 30, "italic"))					
		labelmessage.place(x=1,y=50)
	if ecount == 149:							#should be 199 ecount game end
		spawn_final_popup()


def spawn_popup(image, x, y, duration):					#function to actually create and position the popup images
	popup = ctk.CTkLabel(app, image=image, text="")
	popup.place(x=x, y=y)
	app.after(duration, popup.destroy)

def spawn_final_popup():						#function to create the final popup image and spawn the restart button for the game
	global final_popup
	global restart_button
	global final_image
	global holidaym

	final_image = get_random_image()

	final_popup = ctk.CTkLabel(app, image=final_image, text="")
	final_popup.place(x=1, y=1)

	holidaym = ctk.CTkLabel(					#creates happy holidays message
	app, 								#sends to app (master)
	text='Happy Holidays',
	font=("Time New Roman", 50, "italic"), 				#text
	text_color='red',
	fg_color='transparent'
	)
	
	restart_button = ctk.CTkButton(
	app,
	text='Restart',
	font=("Arial", 20, "italic"),
	command=restart_game
	)
	
	holidaym.place(x=100, y=300)
	restart_button.place(x=225, y=500)

def get_random_image():
	folder = resource_path('popup7')

	image_files = [
		file for file in os.listdir(folder)
		if file.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))
	]

	chosen_file = random.choice(image_files)
	image_path = os.path.join(folder, chosen_file)

	return ctk.CTkImage(
        light_image=Image.open(resource_path(image_path)),
        dark_image=Image.open(resource_path(image_path)),
        size=(600, 600)
    )

def restart_game():
	global count
	global ecount
	global final_popup
	global restart_button
	global labelmessage
	global labelc
	global holidaym

	count = 0
	ecount = 0
	
	labelc.configure(text='')
#	labelmessage.configure(text='')

	if final_popup is not None:
        	final_popup.destroy()
        	final_popup = None

	if restart_button is not None:
		restart_button.destroy()
		restart_button = None

	if labelmessage is not None:
        	labelmessage.destroy()
        	labelmessage = None

	if holidaym is not None:
        	holidaym.destroy()
        	holidaym = None


app = ctk.CTk()								#creates the application object	
app.title('Holiday Button Game')
print('Dont look over here, LOOK AT THE BUTTON!')
ww = 600
wh = 600
app.update_idletasks()							# forces tkinter to calculate window/screen info before placing window
sw = app.winfo_screenwidth()
sh = app.winfo_screenheight()
x = int((sw / 2) - (ww / 2))
y = int((sh / 2) - (wh / 2))
app.geometry(f"{ww}x{wh}+{x}+{y}")					#specs window size (formula puts window in middle of screen)

button_obj = ctk.CTkImage(						#create button PHOTO object
	light_image=Image.open(resource_path('l_button.png')),				#specifies the light image
	dark_image=Image.open(resource_path('d_button.png')),				#specifies the dark image
	size=(200,200)
)

button_frame = ctk.CTkFrame(						#creates the frame
	app, 
	width = 200, 
	height = 200, 
	fg_color='transparent'
)
button_frame.place(x=200,y=200)

image_label = ctk.CTkLabel(						#puts the button_obj image on a label
	button_frame, 
	image=button_obj,
	text=''
	)
image_label.place(x=0,y=0)

button_text = ctk.CTkLabel(						#creates the actuall clickable button object
	button_frame, 							#sends to frame (master)
	text='Click Me',
	font=("Time New Roman", 18, "bold"), 				#text
	text_color='white',
	fg_color='transparent'
	)

button_text.place(relx=0.5,rely=0.5, anchor='center')

secret_end_button = ctk.CTkFrame(
    app,
    width=60,
    height=60,
    fg_color="transparent"
)

secret_end_button.place(x=540, y=540)

secret_end_button.bind("<Button-2>",lambda event: spawn_final_popup())

									# Make both the image and text clickable

image_label.bind("<Button-1>", decider)
button_text.bind("<Button-1>", decider)
button_frame.bind("<Button-1>", decider)

labelc = ctk.CTkLabel(app, text='', font=("Arial", 32, "bold"))		# starts the counter as invisible
labelc.place(x=1,y=1)


popup_img1 = ctk.CTkImage(						#greatjob
	light_image=Image.open(resource_path("popup1.gif")),
	dark_image=Image.open(resource_path("popup1.gif")),
	size=(200,200)
)

popup_img2 = ctk.CTkImage(						#oh no!
	light_image=Image.open(resource_path("popup2.gif")),
	dark_image=Image.open(resource_path("popup2.gif")),
	size=(200,200)
)

popup_img3 = ctk.CTkImage(						#its going down for real
	light_image=Image.open(resource_path("popup3.gif")),
	dark_image=Image.open(resource_path("popup3.gif")),
	size=(200,200)
)

popup_img4 = ctk.CTkImage(						#fix it felix
	light_image=Image.open(resource_path("popup4.gif")),
	dark_image=Image.open(resource_path("popup4.gif")),
	size=(200,200)
)

popup_img5 = ctk.CTkImage(						#come on
	light_image=Image.open(resource_path("popup5.gif")),
	dark_image=Image.open(resource_path("popup5.gif")),
	size=(200,200)
)

popup_img6 = ctk.CTkImage(						#you can do it
	light_image=Image.open(resource_path("popup6.gif")),
	dark_image=Image.open(resource_path("popup6.gif")),
	size=(200,200)
)

app.mainloop()