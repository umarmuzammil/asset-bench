##from cgitb import text
from tkinter import *
from tkinter import messagebox
from Styles import Theme


class MainGUI(Tk):
    def __init__(self, manager) -> None:
        
        Tk.__init__(self)
        self.manager = manager
        self.theme = Theme.Light()

        self.title('Asset Toolkit')
        self.configure(bg=self.theme.RootBG)
        self.geometry('250x450')

        self.columnconfigure(0, weight=1)       
        
        #TOOL MENU
        
        self.menuBar = Menu(self)
        self.filemenu = Menu(self.menuBar, tearoff=0)
        self.menuBar.add_cascade(label="File", menu=self.filemenu)
        self.filemenu.add_command(label="Tool Settings", command = self.OnPressedSettings)        
        self.config(menu = self.menuBar)

        #Buttons Go here
        self.mainFrame = Frame(self, borderwidth = 5, bg = self.theme.FramesBG)
        self.btnAddAsset = Button(self.mainFrame, text="Add", font = self.theme.getFont, bg=self.theme.ButtonsBG, command=self.AppendAsset)
        self.btnCreateTemplete = Button(self.mainFrame, text="Temp",font = self.theme.getFont, bg=self.theme.ButtonsBG,command = self.OnPressedTemplete)
        self.btnLog = Button(self.mainFrame, text="Log",font = self.theme.getFont, bg=self.theme.ButtonsBG, command = self.OnPressedLog)
        self.btnDropboxMirror = Button(self.mainFrame, text="DB Mirror",font = self.theme.getFont, bg=self.theme.ButtonsBG, command = self.OnPressedDbMirror)
        self.btnImportSet = Button(self.mainFrame, text="Import",font = self.theme.getFont, bg=self.theme.ButtonsBG)
        self.btnExportSet = Button(self.mainFrame, text="Export",font = self.theme.getFont, bg=self.theme.ButtonsBG)
        self.btnSession = Button(self.mainFrame, text="Session",font = self.theme.getFont, bg=self.theme.ButtonsBG, command = self.OnPressedSession)

        ##Layout
        self.mainFrame.columnconfigure([0,1,2,3], weight=1,uniform='true')
        self.mainFrame.grid(column='0', row='0', sticky = 'we')
        
        self.btnCreateTemplete.grid(column='0', row='0', sticky = 'we')
        self.btnLog.grid(column='1', row='0', sticky = 'we')
        self.btnDropboxMirror.grid(column='2', row='0', sticky = 'we')
        self.btnAddAsset.grid(column='0', row='1', sticky = 'we')
        self.btnSession.grid(column='1', row='1', sticky = 'we')        
        self.btnImportSet.grid(column='2', row='1',sticky = 'we')
        self.btnExportSet.grid(column='3', row='1',sticky = 'we')   

    def OnPressedLog(self):
        self.manager.WORKLOG_WIN()

    def OnPressedSettings(self):
        self.manager.SETTINGS_WIN()

    def OnPressedDbMirror(self):
        self.manager.DROPBOX_MIRROR()

    def AppendAsset(self):
        self.manager.APPEND_ASSET()

    def RemoveAsset(self):
        self.manager.REMOVE_ASSET()

    def OnPressedSession(self):
        self.manager.LOAD_SESSION()

    def OnPressedTemplete(self):
        def OnPressedOk():            
            if (len(txt.get()) < 2):
              messagebox.showerror("templete Error", "Asset name invalid. Failed to create templete. Try Again.")
            else:
                self.manager.INIT_TEMPLETE(txt.get())
                
            win.destroy()

        win = Toplevel()
        win.title("Enter Asset Name")
        win.resizable(0, 0)
        win.bind('<Return>',lambda event:OnPressedOk())

        txt = Entry(win, width=80)
        btn = Button(win, text="OK", command=OnPressedOk)                   

        txt.grid(column = 0, row=0)
        txt.focus()
        btn.grid(column = 1, row=0)

