from distutils.dir_util import copy_tree
from distutils.file_util import copy_file
from tkinter import filedialog, messagebox
import os


class FileManager():
    @classmethod
    def InitTemplete(self, manager, assetName):
        key = manager.data["toolSettings"]
        asset = assetName
        sourceTemplete = key["templeteDir"]
        destinationFolder = os.path.join(key["assetsDir"], asset)

        # os.makedirs(destinationFolder, exist_ok=True)
        tree = copy_tree(sourceTemplete,destinationFolder)

        for root, dirs, files in os.walk(destinationFolder):
            for name in dirs:
                if(name.find("rc-") != -1):
                    oldName = os.path.join(root, name)
                    newName = os.path.join(root, r"rc-" + asset)
                    os.rename(oldName, newName)
                elif(name.find("working-") != -1):
                    oldName = os.path.join(root, name)
                    newName = os.path.join(root, r"working-" + asset)
                    os.rename(oldName, newName)
    @classmethod
    def DropboxMirror(self, manager):
                #Scope Function 
        def appendFiles(sourceDir,SourceArry,ext):        
            for root,dir,files in os.walk(sourceDir):
                for f in files:
                    if(os.path.splitext(f)[1] == ext):
                        SourceArry.append(os.path.join(sourceDir,f))

        assetPath = filedialog.askdirectory()
        assetName = os.path.split(assetPath)[1]        
        assetWorkingDir = os.path.join(assetPath, r"working-"+assetName)


        dropboxRootDir = manager.data["toolSettings"]["drobpboxMirrorDir"]
        dropboxRcDir = os.path.join(dropboxRootDir,("rc-"+str(assetName)))
        dropboxWorkingDir = os.path.join(dropboxRootDir,("working-"+str(assetName)))
        dropboxSubDirs = ["Final","Bakes","Textures","Project Files", "QA-Working", "Geometry"]

        for d,dir in enumerate(dropboxSubDirs):
            dropboxSubDirs[d] =os.path.join(dropboxWorkingDir,dir)
            os.makedirs(dropboxSubDirs[d], exist_ok= True)

        filestoCopy = [[],[],[],[],[],[]]

        #Create Source Dirs and Check if they Exists and Append the Files if Dirs Exists
        sourceSubExists = True
        sourceExistsFailed = ""
        sourceSubDirs = ["Final","Bakes","Textures","Project Files", "QA-Working", "Geometry"]

        for d,dir in enumerate(sourceSubDirs):
            sourceSubDirs[d] =os.path.join(assetWorkingDir,dir)
            
            if not os.path.exists(sourceSubDirs[d]):
                sourceExistsFailed = sourceSubDirs[d]
                sourceSubExists = False

        ##append files to 5 arrays insides filestocopy based on each sourceSubDirs order
        appendFiles(sourceSubDirs[1],filestoCopy[1],r".exr")
        appendFiles(sourceSubDirs[2],filestoCopy[2],r".exr")
        appendFiles(sourceSubDirs[3],filestoCopy[3],r".hip")
        appendFiles(sourceSubDirs[4],filestoCopy[4],r".zip")
        appendFiles(sourceSubDirs[5],filestoCopy[5],r".fbx")

        if(os.path.exists(assetPath)):
            if sourceSubExists:
                copy_tree(sourceSubDirs[0], dropboxSubDirs[0])
                for f, files in enumerate(sourceSubDirs):
                    for fls in filestoCopy[f]:
                        copy_file(fls,dropboxSubDirs[f])
            else:
                messagebox.showerror("Files Error",f"Missing Folder {sourceExistsFailed}")
        else:
            messagebox.showerror("Asset Error",f"Invalid Asset Directory")