from tkinter import *
from tkinter import filedialog
import os
import shutil


# Class for GUI
class GUI(Tk):


    # To set the dimensions of the window
            def __init__(self):
                        super().__init__()
                        self.geometry('400x200')


    # To get the path, Ask for a directory, and return the file name
            def gettingPath(self):
                        self.path = filedialog.askdirectory()
                        return self.path


    # Construction of a button to start the operation
            def startButton(self, path_value):
                        self.button_Frame = Frame(self)
                        self.button_Frame.pack()
                        self.start_Button = Button(self.button_Frame, text='Start', command=lambda: self.startOperation(path_value)).grid(row=0, column=0)


    # To organize files
            def startOperation(self, path_value):
                        count = 0
                        os.chdir(path_value)
                        self.file_list = os.listdir()
                        no_of_files = len(self.file_list)


        # To check if the folder is empty
                        if len(self.file_list) == 0:
                                    self.error_label = Label(text="Error!! Empty folder").pack()
                                    exit()
                        for file in self.file_list:


            # To create a folder for PNG extension images
                                    if file.endswith(".png"):
                                                self.dir_name = "PNGFiles"
                                                self.new_path = os.path.join(path_value, self.dir_name)
                                                self.file_list = os.listdir()
                                                if self.dir_name not in self.file_list:
                                                            os.mkdir(self.new_path)
                                                shutil.move(file, self.new_path)


            # To create a folder for txt extension files
                                    elif file.endswith(".txt"):
                                                self.dir_name = "TextFiles"
                                                self.new_path = os.path.join(path_value, self.dir_name)
                                                self.file_list = os.listdir()
                                                if self.dir_name not in self.file_list:
                                                            os.mkdir(self.new_path)
                                                shutil.move(file, self.new_path)
                                    count = count+1


                        if(count == no_of_files):
                                    success = Label(text="Files organized Successfuly!").pack()
                        else:
                                    error = Label(text="Failed").pack()


# To run the application
if __name__ == '__main__':
            object = GUI()
            path = object.gettingPath()
            object.startButton(path)
            object.mainloop()