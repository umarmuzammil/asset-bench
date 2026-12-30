from Styles import Theme
from tkinter import END, StringVar, Toplevel, Button, Entry 
from tkinter import LabelFrame, Text, font, Menu, messagebox
import json,datetime,os

class Worklog(Toplevel):
    
    def __init__(self,path) -> None:        
        self.routineConfigPath = path
        self.notesData = None
        self.username = ""              
        self.assetID = "Asset"
        self.keywordsList = []
        self.todayKeywords = []
        self.yesterdayKeywords = []

        self.InitRoutineConfig()  
        self.UpdateAttributes()

        self.theme = Theme.Light()

        ## GUI WINDOWS BUTTONS
        Toplevel.__init__(self,bg = '#F29F05')
        self.title("Worklog")
        self.geometry("400x300")
        self.columnconfigure(0, weight= 1)
        self.rowconfigure([0,1,2], weight= 1, uniform = "true")
        self.protocol("WM_DELETE_WINDOW", self.WN_CLOSE_EVENT)
         #TOOL MENU
        
        self.menuBar = Menu(self)
        self.filemenu = Menu(self.menuBar, tearoff=0)
        self.menuBar.add_cascade(label="File", menu=self.filemenu)
        self.filemenu.add_command(label="Set Username", command = self.OnPressedSetName)        
        self.config(menu = self.menuBar)

        self.keywordsFrame = LabelFrame(self,bg = self.theme.FramesBG, text= "Daily keywords")
        self.textEntryField = Text(self,font = self.theme.getFont, height= 7, width= 52, bg =self.theme.ButtonsBG)
        self.btnCopy =  Button(self, text= "copy",font = self.theme.getFont, bg= self.theme.ButtonsBG, command = self.OnPressedCopy)
        self.KeywordBtnsFromConfig()

        ##Layout
        
        self.keywordsFrame.grid(column = 0, row=0, sticky = 'wesn')       
        self.textEntryField.grid(column = 0, row=1, sticky = 'wesn')
        self.btnCopy.grid(column = 0, row=2, columnspan = 2, rowspan=2,  sticky = 'wesn') 

        self.SetRoutineText()
        
    def InitRoutineConfig(self):
        if not os.path.exists(self.routineConfigPath):
            with open(self.routineConfigPath, "w") as f:
                config = {
                    "Username":"user",
                    "AssetID":"12345",
                    "Prefix":["Continue", "Working on", "Finish"],
                    "Keywords":["Pre_alignment","Unwrapping","Baking","Texturing","Tiling","Alignment"],
                    "Sufix":["Done","Finished"],
                    "Today":[],
                    "Yesterday":[]
                }
                json.dump(config, f)
        else:
            with open(self.routineConfigPath, "r") as f:
                self.notesData = json.load(f) 


    def UpdateAttributes(self):
            self.username = self.notesData["Username"]
            self.keywordsList = self.notesData["Keywords"]
            self.yesterdayKeywords = self.notesData["Yesterday"]

    def OnPressedSetName(self):
        def OnPressedOk():            
            if (len(txt.get()) < 2):
                messagebox.showwarning("Name Warning", "Name too small. Try Again.")
            else:
                self.username = txt.get()
                self.notesData["Username"] = self.username
                self.SetRoutineText()
                
            win.destroy()
        win = Toplevel()
        win.title("Enter Your Name")
        win.resizable(0, 0)
        win.bind('<Return>',lambda event:OnPressedOk())

        txt = Entry(win, width=30)
        btn = Button(win, text="OK", command=OnPressedOk)

        txt.grid(column = 0, row=0)
        txt.focus()
        btn.grid(column = 1, row=0)

    def BoldThisText(self, textToFind=""):        
        endIndex = StringVar()
        startIndex  = self.textEntryField.search(textToFind, "1.0", count=endIndex)
        self.textEntryField.tag_configure("bold", font = font.Font(size = 11, weight ="bold"))
        self.textEntryField.tag_add("bold", startIndex,startIndex[:2]+endIndex.get())

    def KeywordBtnsFromConfig(self):
        for i, key in enumerate(self.keywordsList):
            btn = Button(self.keywordsFrame, text = key, bg =self.theme.ButtonsBG, command = lambda k=key :self.OnPressedKeyword(k))
            btn.grid(column=i, row=2, sticky = 'we')

    def OnPressedKeyword(self, key):       
        self.todayKeywords.append(key)        
        self.SetRoutineText()

    def OnPressedCopy(self):
        self.textEntryField.clipboard_clear()
        self.textEntryField.clipboard_append(self.textEntryField.get("1.0", END))

    def SetRoutineText(self):        
        ttext = ",".join( self.todayKeywords)
        ytext = ",".join( self.yesterdayKeywords)

        line1 = f"{self.username} : {datetime.datetime.today().strftime('%A')} {datetime.date.today()} \n" 
        line2 = f"Today : {ttext}\n"
        line3 = f"Yesterday : {ytext}"

        self.textEntryField.delete('1.0', END)
        self.textEntryField.insert('1.0', line1+line2+line3) 

        self.BoldThisText(self.username)
        self.BoldThisText("Today")        
        self.BoldThisText("Yesterday")    

    def StoreSession(self):
        self.notesData["Yesterday"] = self.todayKeywords

        #Update File
        with open(self.routineConfigPath, "w") as f:            
            f.seek(0)
            json.dump(self.notesData,f)
            f.truncate()
            
    def WN_CLOSE_EVENT(self):
        self.StoreSession()
        self.destroy()
