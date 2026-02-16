import FreeSimpleGUI as sg
from ZIP_extractor import extract_archive

sg.theme("Black")
label1 = sg.Text("select archive")
input1 = sg.Input()
choose_button1 = sg.FileBrowse("choose" , key = "archive")
label2 = sg.Text("Select destination")
input2 = sg.Input()
choose_button2 = sg.FolderBrowse("choose" , key = "folder")
extract_button = sg.Button("extract", key = "extract")
output_label = sg.Text(key = "output" , text_color="green")

layout = [[label1 , input1 , choose_button1] ,
          [label2 , input2 , choose_button2] ,
          [extract_button , output_label]]

win = sg.Window("Archive Extractor" , layout = layout)

while True:
    event, values = win.read()
    if event =="extract":
        archive_path = values["archive"]
        destination = values["folder"]
        extract_archive(archive_path, destination)
        win["output"].update(value = "complete!")

    if event == sg.WIN_CLOSED:
        break

win.close()