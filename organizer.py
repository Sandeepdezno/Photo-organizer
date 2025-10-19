import os
from PIL import Image #image tool from Pillow
from datetime import datetime
import tkinter as tk #GUI Tool Kit
from tkinter import filedialog #File Dialog
import sys #New Feature
import subprocess #New Feaure
#import time

root = tk.Tk() #Create Hidden window
root.withdraw() #Hide the main window

print("Please choose the folder with the assorted photos.")

#Open Window
folder_path = filedialog.askdirectory(title = "Select your Folder with Photos")

if not folder_path:
    print("No Folder Selectes. The Program will now Exit")

else:
    
    print(f"Awsome!. Let's organize the photos in folder: '{folder_path}'")
    os.chdir(folder_path) #Changing work location

    files_moved = 0

    all_files = os.listdir('.')
    #print(all_files)
    print("Organizing the photos in folders....")

    for filename in all_files:
        if filename.lower().endswith('.jpg') or filename.lower().endswith('.jpeg'):

            try:
                #open image
                img = Image.open(filename)
                #get exif data
                exif_data = img._getexif()

                img.close()

                #"Date Taken" code : 36867
                if exif_data and 36867 in exif_data:
                    date_str = exif_data[36867]
                    #print(f"Photo '{filename}' was taken on: '{date_str}' ")

                    #create folder
                    date_obj = datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
                    folder_name = date_obj.strftime('%Y_%b')

                    #Check if folder already exists
                    if not os.path.exists(folder_name):
                        print(f"Creating a New Folder : '{folder_name}' ")
                        os.makedirs(folder_name)
                    
                    #time.sleep(0.5)
                    #Moving Files to folders

                    os.rename(filename, os.path.join(folder_name, filename))
                    print(f"Moved '{filename}' to '{folder_name}' ")
                    files_moved += 1

            except Exception as e:

                print(f"Could not process '{filename}' Because '{e}' ")    

print(f"\n All Done!!! \n Photos Moved: '{files_moved}'")
            
#Open the Folder for the User after cleaning up 

print(f"Opening the folder '{folder_path}'")

try:
    if sys.platform == "win32": #Windows
        os.startfile(folder_path)
    elif sys.platform == "darwin": #macos
        subprocess.Popen(["open", folder_path])
    else: #UNIX
        subprocess.Popen(["xdg-open", folder_path])
    
except Exception as e:
    print(f"Sorry, Could Not open folder Automatically. Reason: '{e}'")

        
    



