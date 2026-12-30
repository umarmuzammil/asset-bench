from Worklog import Worklog
from Settings import Settings
from AssetFrameGUI import AssetFrameGUI
from MainGUI import MainGUI
from FileUtils import FileManager
import json,os



class AssetManager:
    PATH_ROUTINE_CONFIG = r"routineConfig.json"
    PATH_ASSET_CONFIG = r"toolConfig.json"
    assetInstances = []
    root = None
    data = None

    def __init__(self) -> None:        
        self.root = MainGUI(self)
        self.root.protocol("WM_DELETE_WINDOW", self.WN_CLOSE_EVENT)
        self.InitToolConfiguration()


    def InitToolConfiguration(self):
        if not os.path.exists(self.PATH_ASSET_CONFIG):
            with open(self.PATH_ASSET_CONFIG, "w") as f:
                config = {
                            "toolSettings":{
                                "username":"",
                                "templeteDir":"",
                                "assetsDir":"",
                                "drobpboxMirrorDir":""        
                            },
                            "toolSession":{
                                "runtimeCount":0
                            },

                            "runtimeAssets":[],
                            "sessionAssets":[],
                            "exportedAssets":[]
                }

                json.dump(config, f)
                self.data = config
        else:
            with open(self.PATH_ASSET_CONFIG, "r") as f:                
                self.data =json.load(f)


    def WORKLOG_WIN(self):
        Worklog(self.PATH_ROUTINE_CONFIG)

    def SETTINGS_WIN(self):
        Settings(self)
    
    def INIT_TEMPLETE(self, assetName):
        FileManager.InitTemplete(self,assetName)

    def DROPBOX_MIRROR(self):
        FileManager.DropboxMirror(self)        

    def APPEND_ASSET(self):
        self.assetInstances.append(AssetFrameGUI(self.root, False))

    def REMOVE_ASSET(self):
        for i, asset in enumerate(self.assetInstances):
            if not asset.alive:self.assetInstances.pop(i)

    def LOAD_SESSION(self):
        count = self.data["toolSession"]["runtimeCount"]            
        if(self.assetInstances == [] and count !=0):
            for i in range(0, count):                
                self.assetInstances.append(AssetFrameGUI(self.root, True))
        else:
            print("Assets are already in Session. Load when Empty")
            

    #CLOSE EVENT BEFORE CLOSING THE TOOL
    def WN_CLOSE_EVENT(self):
        #Update Configuration File
        with open(self.PATH_ASSET_CONFIG, "r+") as f:
                count = self.data["toolSession"]["runtimeCount"] = len(self.assetInstances)
                json.dump(self.data, f)
                f.truncate()
        #Destroy Window
        self.root.destroy()

manager = AssetManager()
manager.root.mainloop()