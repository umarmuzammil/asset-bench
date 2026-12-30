import os,json##, xNormal
class Baker:
    # xNormal.path = "C:\\Program Files\\xNormal\\3.19.3\\x64\\xNormal.exe"
    BATCH = 0
    def __init__(self) -> None:
        self.assetConfigPath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assetConfig.json")
        self.assetAttributes = None

        with open(self.assetConfigPath, mode = "r") as f:
                self.assetAttributes=json.load(f)

        if(self.BATCH == 0):
            pass
        else:
            pass
        

    def DirResolve(self, assetPath,assetHighpoly, assetLowpoly,assetTextureToBake):
        # filePath = os.path.abspath(os.path.dirname(__file__))
        # os.chdir(filePath)
        # os.chdir('../')
        # os.chdir('../')
        # path = os.getcwd()
        dir, folder = os.path.split(assetPath)
        rcDir = os.path.join(assetPath , ("rc-" + folder))
        workingDir = os.path.join(assetPath , ("working-" + folder)).replace('\\', '/')

        bakeObjectsHighList = list(self.assetAttributes["bakeObjectsHigh"][assetHighpoly])
        bakeObjectsLowList = list(self.assetAttributes["bakeObjectsLow"][assetLowpoly])
        texturesToBakeList = assetTextureToBake
        print(bakeObjectsHighList)
        print(bakeObjectsLowList)
        print(texturesToBakeList)


        def MeshExists(lst):
            for l in lst:
                tempPathFbx = workingDir + "/" + l + ".fbx"
                tempPathObj = workingDir + "/" + l + ".Obj"
                if os.path.exists(tempPathFbx):
                    return tempPathFbx
                if os.path.exists(tempPathObj):
                    return tempPathObj                    
        
        
        objLow = MeshExists(bakeObjectsLowList)
        objHigh = MeshExists(bakeObjectsLowList)
        textureOut = workingDir + r"/bakes/baked_.exr"
        colorTexture = rcDir + r"/RM_UV_u0_v0.png"

        return objLow,objHigh,colorPath,colorTexture

    def Batch(self):
        pass

    def Unit(self, assetPath, highId, lowId, texturesToBake, tool):
        print(assetPath)
        self.DirResolve(assetPath, highId, lowId,texturesToBake)
        self.xNormalBake()

    def xNormalBake(self, pathHigh, pathLow, pathTexture,colorBake):
        high_config = xNormal.high_mesh_options(pathHigh, scale=1.0, base_texture=pathTexture)
        low_config = xNormal.low_mesh_options(pathLow, scale=1.0)
        generation_config = xNormal.generation_options(
        colorBake, width=8192, height=8192, edge_padding=16,  bucket_size=32, normals_high_texture=True)

        config = xNormal.config([high_config], [low_config], generation_config)
        xNormal.run_config(config)






