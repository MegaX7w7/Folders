# This script is used to clean up the folders in the selected folder.
#os: this module/library provides the methods to navigate through the system files and directories.
import os 
#shitils: shellutilites this module/library provides the methods to delete files and directories.
import shutil
import time


ruleset = {
    "img_files": [".jpeg",".png",".svg",".webp",".img",".jfif",".gif", ".JPEG", ".jpg"],
    "installers, executables": [".exe",".msi"],
    "compressed_files": [".7z",".rar",".zip"],
    "documents": [".pdf",".docx",".pptx",".xlsx",".xls", "csv"],
    "text_files":[".txt",".json"],
    "shortcuts":[".ink"],
    "Databases/queries" : [".sql", ".csv"],
    "Audio" : [".mp3", ".wav", ".flac", ".ogg"]
}
##To be changed

mapping_ext={}
for rule_cat, rule_ext in ruleset.items():
    for ext in rule_ext:
        mapping_ext[ext] = rule_cat

print("Name still a wip")

print("Select Folder")
path = input() #works like scanner on java so keep that in mind


print("The selected folder is:\n"+path+"\nFiles will be sorted depending on their extention.")

def get_content (folder_cont):
    if os.path.exists(folder_cont):
        filelist = os.listdir(folder_cont)
        for file in filelist:
            print (file)
        return 
    else:
        return print("Folder not found, check syntax for typos.")
    
def sort_items(path):
    filelist = os.listdir(path)
    for file in filelist:
        file_path = os.path.join(path, file)
        name , ext = os.path.splitext(file)
        if ext in mapping_ext:
            ##if the file contains a valid extention in the ruleset
            rule_cat = mapping_ext[ext]
            new_path = os.path.join(path, rule_cat)
            os.makedirs(new_path, exist_ok=True)
            shutil.move(file_path, new_path)
            print("Se ha movido el archivo:\n"+name+"\nA la carpeta:\n"+new_path)

print("Content on folder:\n"+path)
copyfolder=get_content(path)
folder1 = copyfolder
get_content(path)
print("Files will be sorted and new folder may be created. Do you want to continue?:\nY/N")
answer=input().lower()
while answer not in ("y", "n"):
    print("Files will be sorted and new folder may be created. Do you want to continue?:\nY/N")
    answer=input().lower()
    time.sleep(30)

sort_items(path)
print("check folder")




