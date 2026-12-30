from random import uniform
from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox, Labelframe, Separator
from Asset import Asset
from BakerUtils import Baker
import os, json


class AssetFrameGUI(Asset):
    def __init__(self, Parent, session):
        Asset.__init__(self, session)
        self.session = session
        self.parent = Parent
        self.availableR = Parent.grid_size()[1]  
        self.assetFrame = LabelFrame(Parent, text=self.getLabelText, bg= 'grey')
        self.assetSubFrameA = Frame(self.assetFrame, bg = 'grey')
        self.assetSubFrameB = Frame(self.assetFrame, bg = 'grey')


        ##Create Asset GUI
        self.btnisMaster = Button(self.assetFrame, text='m', width=1, bg= 'white', command= self.onPressedisMaster)
        self.btnDestroy = Button(self.assetFrame, text='x', bg= 'white', command= self.onPressedDestroy)
        self.btnBaker = Button(self.assetSubFrameA,text='Baker', bg= 'white', command= self.onPressedBaker)
 
        self.btnSubstance = Button(self.assetSubFrameB, text='->P', bg= 'white')
        # self.btnTexturesToBake = Button(self.assetSubFrameA, text='A+N', bg= 'white')
        # self.btnTexturesToBake = Button(self.assetSubFrameA, text='A+N', bg= 'white')
        


        ## Layout Assets

        self.assetFrame.columnconfigure([1,2], weight = 1, uniform="true")
        self.assetFrame.grid(column = 0, row = self.availableR , sticky = 'we')

        self.assetSubFrameA.columnconfigure([0], weight = 1, uniform='true')
        self.assetSubFrameA.grid(column = 1, row = 0, sticky = 'wesn')

        self.assetSubFrameB.columnconfigure([0,1], weight = 1)
        self.assetSubFrameB.grid(column = 2, row = 0, sticky = 'wesn')

        self.btnBaker.grid(column = 0, row = 0, sticky = 'we')


        self.btnSubstance.grid(column = 0, row = 0, sticky = 'we')


        self.btnisMaster.grid(column = 0, row = 0, rowspan = 2, sticky = 'wsn')               
        self.btnDestroy.grid(column = 3, row = 0,rowspan = 2, sticky = 'esn')


    @property
    def getLabelText(self):
        return ("Asset - " + str(self.assetID) + (" - master" if self.master else " - default"))
    def UpdateButtonAttrib(self,btn, text, bg = "white", relief = "raised"):
        btn["text"] = text
        btn["relief"] = relief 
        btn["bg"] = bg

    def onPressedisMaster(self):
        self.master = not self.master
        if self.master:            
            self.UpdateButtonAttrib(self.btnisMaster, "m", "green", "sunken")
        else:            
            self.UpdateButtonAttrib(self.btnisMaster, "m", "white", "raised")
        self.assetFrame["text"]= self.getLabelText
    def onPressedBaker(self):
        AssetBakerGUI(self)

    def onPressedTile(self):
        pass
    
    def onPressedDestroy(self):
        self.assetFrame.destroy()
        self.alive = False
        self.parent.RemoveAsset()

        
class AssetBakerGUI(Toplevel):
    def __init__(self, parent) -> None:
        Toplevel.__init__(self,bg = '#F29F05')

        bakeObjectsHighList = list(parent.assetAttributes["bakeObjectsHigh"].keys())
        bakeObjectsLowList = list(parent.assetAttributes["bakeObjectsLow"].keys())
        bakeTexturesList = list(parent.assetAttributes["bakeTextures"].keys())

        self.assetConfigPath = parent.assetConfigPath
        self.assetPath = parent.path
        self.presetList = []
        self.bakerData = None        
        self.InitBakerData()


        self.title("Asset Baker")
        self.geometry("300x250")
        self.columnconfigure([0,1,2], weight= 1,uniform = 'true')
        self.rowconfigure([0,1], weight= 1, uniform='true')
        self.protocol("WM_DELETE_WINDOW", self.WN_CLOSE_EVENT)


        self.frameLow = Labelframe(self, text = 'Lowpoly')
        self.frameHigh = Labelframe(self, text = 'Highpoly')
        self.frameTextures = Labelframe(self, text = 'Textures')
        self.frameBakeTool = Labelframe(self, text = 'Bake Tool')
        self.framePreset = Labelframe(self, text = 'Select Preset')
        self.frameBake = Labelframe(self, text = 'Bake')
        self.btnBake = Button(self.frameBake, text = 'Bake', command = self.OnPressBake)  

        low_var = StringVar(value=bakeObjectsLowList)        
        high_var = StringVar(value=bakeObjectsHighList)
        tex_var = StringVar(value=bakeTexturesList)
        tool_var = StringVar(value=('Xnormal', 'Substance','Knald'))
        preset_var = StringVar(value = [p["Name"] for p in self.presetList])


        self.listboxLow = Listbox(self.frameLow, listvariable=low_var, exportselection=False) 
        self.listboxHigh= Listbox(self.frameHigh, listvariable=high_var,exportselection=False) 
        self.listboxTextures = Listbox(self.frameTextures, listvariable=tex_var, selectmode='extended',exportselection=False)
        self.listboxTool = Listbox(self.frameBakeTool, listvariable=tool_var, selectmode='extended',exportselection=False)
        self.listboxPreset = Listbox(self.framePreset,width=0, height=0, listvariable=preset_var,exportselection=False)
        self.listboxPreset.bind('<<ListboxSelect>>', self.OnPresetSelect)
        self.txtPresetName = Entry(self.framePreset,textvariable="Enter Name")
        self.btnPresetAdd = Button(self.framePreset,text= '+', command = self.OnPresetAdd)
        self.btnPresetRemove = Button(self.framePreset,text = '-', command = self.OnPresetRemove)


        self.frameLow.grid(column=0, row=0, sticky='wesn')
        self.frameHigh.grid(column=1, row=0, sticky='wesn')
        self.frameTextures.grid(column=2, row=0, sticky='wesn')
        self.frameBakeTool.grid(column=0, row=1, sticky='wesn')
        self.framePreset.grid(column=1, row=1, sticky='wesn')
        self.frameBake.grid(column=2, row=1, sticky='wesn')

        #Frame Configurations
        self.frameLow.columnconfigure([0], weight = 1)
        self.frameHigh.columnconfigure([0], weight = 1)
        self.frameTextures.columnconfigure([0], weight = 1)
        self.frameBakeTool.columnconfigure([0], weight = 1)
        self.framePreset.columnconfigure([0,1], weight=1, uniform='true')
        self.frameBake.columnconfigure([0], weight = 1)

        self.frameLow.rowconfigure([0], weight = 1)
        self.frameHigh.rowconfigure([0], weight = 1)
        self.frameTextures.rowconfigure([0], weight = 1)
        self.frameBakeTool.rowconfigure([0], weight = 1)
        self.framePreset.rowconfigure([2], weight=1)
        self.frameBake.rowconfigure([0], weight = 1)


        self.listboxLow.grid(column=0, row=0, sticky='wesn')
        self.listboxHigh.grid(column=0, row=0, sticky='wesn')
        self.listboxTextures.grid(column=0, row=0, sticky='wesn')
        self.listboxTool.grid(column=0, row=0, sticky='wesn')

        self.txtPresetName.grid(column=0, row=0, columnspan=2, sticky = 'wesn')
        self.btnPresetAdd.grid(column=0, row=1, sticky = 'wesn')
        self.btnPresetRemove.grid(column=1, row=1, sticky = 'wesn')
        self.listboxPreset.grid(column=0, row=2, columnspan=2, sticky='wesn')

        self.btnBake.grid(column=0, row=0, sticky='wesn')
    
    def InitBakerData(self):
        with open(self.assetConfigPath, "r") as f:
            self.bakerData = json.load(f) 
        self.presetList = self.bakerData["Presets"]

    def OnPressBake(self):        
        low = self.listboxLow.get(ACTIVE)
        high = self.listboxHigh.get(ACTIVE)
        textures = [self.listboxTextures.get(idx) for idx in self.listboxTextures.curselection()]
        tool  = self.listboxTool.get(ACTIVE)


        ##CREATE A BAKE INSTANCE HERE, WITH PATH as LIST IN CONSTRUCTOR
        # RUN THE BAKE FUNCTION HERE
        # BAKE SHOULD RESOLVE THE PATHS AND BAKE DEPENDING ON TOOL 
        bakerInstance = Baker()
        bakerInstance.Unit(self.assetPath,high,low,textures,tool)

    def OnPresetSelect(self, evt):
        def SetListBoxByPreset(lstBox, itemName):
            lstBox.selection_clear(0, END)
            l = lstBox.get(0,END)
            for index,p in enumerate(l):
                if p == itemName:
                    lstBox.select_set(index)
                else:
                    for item in itemName:
                        if p == item:                    
                            lstBox.select_set(index)

        w = evt.widget
        name = w.get(int(w.curselection()[0]))
        for i,p in enumerate(self.presetList):
            if name == p["Name"]:
                SetListBoxByPreset(self.listboxLow, p["Low"])
                SetListBoxByPreset(self.listboxHigh, p["High"])
                SetListBoxByPreset(self.listboxTextures, p["Textures"])
                SetListBoxByPreset(self.listboxTool, p["Tool"])
    def OnPresetAdd(self):
        presetName = None
        if(self.txtPresetName.get() != ""):
            presetName = self.txtPresetName.get()
        else:
            messagebox.showwarning("Preset Name", "Enter Preset Name.")
            return False
        self.listboxPreset.insert(0, presetName)
        textures = [self.listboxTextures.get(idx) for idx in self.listboxTextures.curselection()]        
        preset = {
        "Name": presetName,
        "Low": self.listboxLow.get(ACTIVE),
        "High": self.listboxHigh.get(ACTIVE),
        "Textures": textures,
        "Tool": self.listboxTool.get(ACTIVE)
        }

        self.presetList.append(preset)

        print(self.presetList)
    def OnPresetRemove(self):
        name = self.listboxPreset.get(ACTIVE)
        for i,p in enumerate(self.presetList):
            if name == p["Name"]:
                self.presetList.pop(i)

        selection = self.listboxPreset.curselection()
        self.listboxPreset.delete(selection[0])
    def StoreSession(self):
        self.bakerData["Presets"] = self.presetList
        #Update File
        with open(self.assetConfigPath, "w") as f:            
            f.seek(0)
            json.dump(self.bakerData,f)
            f.truncate()
    def WN_CLOSE_EVENT(self):
        self.StoreSession()
        self.destroy()

        
        