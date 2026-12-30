from Styles import Theme
from tkinter import Toplevel, Button,Label, Entry,LabelFrame
import json



class Settings(Toplevel):

    def __init__(self, manager) -> None:
        self.manager = manager

        Toplevel.__init__(self,bg = '#F29F05')

        self.assetConfigPath = self.manager.PATH_ASSET_CONFIG
        self.title("Tool Settings")
        self.geometry("600x180")
        self.columnconfigure([0], weight= 1)
        self.rowconfigure([0], weight= 1)

        self.frameSettings = LabelFrame(self, bg = 'grey', text = "Settings")
        self.labelUsername = Label(self.frameSettings, text = "User Name")
        self.entryUsername = Entry(self.frameSettings, width=5)
        self.labelTempletePath = Label(self.frameSettings, text = "Templete Path")
        self.entryTempletePath = Entry(self.frameSettings, width=5)
        self.labelAssetWorkingDir = Label(self.frameSettings, text = "Assets Dir")
        self.entryAssetsDir = Entry(self.frameSettings, width=5)
        self.labelDropboxMirrorDir = Label(self.frameSettings, text = "DropboxMirror Dir")
        self.entryDropboxMirrorDir = Entry(self.frameSettings, width=5)

        self.btnApplySettings =  Button(self, text="Apply Settings", command = self.OnPressedApplySettings)
        
        self.frameSettings.grid(column=0, row=0, padx= 5, pady =5, sticky='wesn')
        self.frameSettings.columnconfigure([1], weight=1)
        self.labelUsername.grid(column=0, row=0,padx=10, sticky='we')        
        self.entryUsername.grid(column=1, row=0,padx=10, sticky='we')
        self.labelTempletePath.grid(column=0, row=1,padx=10, sticky='we')        
        self.entryTempletePath.grid(column=1, row=1,padx=10, sticky='we')
        self.labelAssetWorkingDir.grid(column=0, row=2,padx=10, sticky='we')        
        self.entryAssetsDir.grid(column=1, row=2,padx=10, sticky='we')
        self.labelDropboxMirrorDir.grid(column=0, row=3,padx=10, sticky='we')        
        self.entryDropboxMirrorDir.grid(column=1, row=3,padx=10, sticky='we')
        

        self.btnApplySettings.grid(column=0, row=1,columnspan=2, padx= 5, pady=5, sticky = 'wes')

        self.FetchSettings()
    def FetchSettings(self):
            data = self.manager.data["toolSettings"]
            if not (data["username"] is None):
                self.entryUsername.insert(0, data["username"])
                self.entryTempletePath.insert(0, data["templeteDir"])
                self.entryAssetsDir.insert(0, data["assetsDir"])
                self.entryDropboxMirrorDir.insert(0, data["drobpboxMirrorDir"])


    def OnPressedApplySettings(self):         
            self.manager.data["toolSettings"]["username"] = self.entryUsername.get()
            self.manager.data["toolSettings"]["templeteDir"] = self.entryTempletePath.get()
            self.manager.data["toolSettings"]["assetsDir"] = self.entryAssetsDir.get()
            self.manager.data["toolSettings"]["drobpboxMirrorDir"] = self.entryDropboxMirrorDir.get()
