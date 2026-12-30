class Theme:

    class Dark:
        fontName = "Trajan Pro"
        fontSize = 9
        fontWeight = "bold"

        RootBG = "#0D0D0D"
        FramesBG = "#435953"
        SubFramesBG = "#242625"
        ButtonsBG = '#BFB6A4'

        @classmethod
        @property 
        def getFont(self):
            return (self.fontName,self.fontSize)
    class Light:
        fontName = "Trajan Pro"
        fontSize = 9
        fontWeight = "bold"

        RootBG = "#36454F"
        FramesBG = "#818589"
        SubFramesBG = "#D3D3D3"
        ButtonsBG = '#899499'
        @classmethod
        @property 
        def getFont(self):
            return (self.fontName,self.fontSize)
    class Bebop:
        fontName = "Trajan Pro"
        fontSize = 9
        fontWeight = "bold"

        RootBG = "#6BBF98"
        FramesBG = "#F26A4B"
        SubFramesBG = "#242625"
        ButtonsBG = '#F2B84B'

        @classmethod
        @property 
        def getFont(self):
            return (self.fontName,self.fontSize)
    class Blues:
        pass