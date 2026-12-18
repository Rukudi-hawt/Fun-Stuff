import customtkinter as ctk

# //str_to_edit = input('Input the text that you would like to add underscores to:  ')

# # for i in range(0, len(str_to_edit) - 1, 1):
# #      if str_to_edit[i] == '':
# #           str_to_edit[i] = '_'

# #Do I have to have a while loop to keep my programme running indefinetely?

# for x in lst_chars:
#      if x in str_to_edit:
#           str_to_edit = str_to_edit.replace(x, '_')

# if '#' in str_to_edit and str_to_edit[1] == '#':
#      str_to_edit = str_to_edit
# elif '#' in str_to_edit and str_to_edit[1] != '#':
#      str_to_edit = str_to_edit.replace('#', '')
#      str_to_edit = '#' + str_to_edit
# else:
#      str_to_edit = '#' + str_to_edit

# str_to_edit = str_to_edit.replace(' ', '_')

# print(str_to_edit)

lst_chars = [
     '~', '?', '<', '>', ']', '{', '}', '}', '!', '@', 
     '$', '%', '^', '*', '&', '(', ')', ')', '*', '+', 
    '`', "'", '"', ':']

str_to_edit = ''
def get_input_box():
     global str_to_edit
     str_to_edit = input_box.get()

     for x in lst_chars:
          if x in str_to_edit:
               str_to_edit = str_to_edit.replace(x, '_')

     if '#' in str_to_edit and str_to_edit[1] == '#':
          str_to_edit = str_to_edit
     elif '#' in str_to_edit and str_to_edit[1] != '#':
               str_to_edit = str_to_edit.replace('#', '')
               str_to_edit = '#' + str_to_edit
     else:
          str_to_edit = '#' + str_to_edit

     str_to_edit = str_to_edit.replace(' ', '_')

     return str_to_edit
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("Underscore Remover")
app.geometry("750x450")

label = ctk.CTkLabel(

     app,
     text = "Input the text that you would like to add underscores to:",
     font = ("Calibri", 28)

)
label.pack(pady=35)

input_box = ctk.CTkEntry(

     app,
     placeholder_text = "Input string here...",
     font = ("Calibri", 28),
     width = 450

)
input_box.pack(pady = 40)

return_button = ctk.CTkButton(

     app,
     font = ("Calibri", 28),
     text = "Return string",
     command = lambda: print(get_input_box()),

)
return_button.pack(pady = 45)


app.mainloop()