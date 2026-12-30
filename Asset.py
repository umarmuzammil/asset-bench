import enum
import os, json, re
from tkinter import filedialog, messagebox
import BakerUtils

class Asset:   
    
    assetConfigPath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assetConfig.json")

    def __init__(self, session) -> None:
        self.assetAttributes = None
        self.session = session
        self.path = None 
        self.assetID = None
        self.alive = True
        self.master = False
        self.count  = 0

        ##Bake Variables
        self.bakeObject = ""
        self.bakeTextures = ""

        if self.assetConfigExists:
            with open(self.assetConfigPath, mode = "r") as f:
                self.assetAttributes=json.load(f)

        if(self.session):
            "Session Based Load"
        else:
            self.ResolveAssetDir()

        self.ResolveAssetID()

    def ResolveAssetDir(self):
        dirPath = filedialog.askdirectory()
        if(os.path.exists(dirPath)):
            self.path = dirPath
        else:
            messagebox.showerror("Path Error", "Directory Invdalid")
    def ResolveAssetID(self):
        if(self.path != None):
            pattern = re.compile(r"\d\d\d\d\d")
            found = pattern.findall(self.path)
            self.assetID = found[0] if found else os.path.split(self.path)[1]        

    @property
    def assetConfigExists(self):
        return os.path.exists(self.assetConfigPath) 

    def __del__(self):
        pass
