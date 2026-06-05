import maya.cmds as cmds

class MR_Window(object):
    
    def __init__(self):
            
        self.window = "thisWindow"
        self.title = "Joint Creator"
        self.size = (450, 150)
            
    
        if cmds.window(self.window, exists = True):
            cmds.deleteUI(self.window, window=True)
            
     
        self.window = cmds.window(self.window, title=self.title, widthHeight=self.size)

        cmds.columnLayout()
        cmds.text('   Creating joints on selected vertices...', h=25, align='left', font="boldLabelFont" )
        
        cmds.columnLayout(  adjustableColumn=True,
            columnAlign='left',
            columnOffset=('left', 15))
    
     

        cmds.separator(height=20, width=400)
        self.jointName = cmds.textFieldGrp(label = 'Group Name: ', text='Joint Name',columnWidth2=(70, 100),columnAlign2=('left', 'left'))
        self.radius = cmds.floatFieldGrp(label = 'Joint Radius: ', value1=0.5,columnWidth2=(70, 40),columnAlign2=('left', 'left'))
        self.orient = cmds.checkBoxGrp(label='World Orient: ', value1=True,columnWidth2=(70, 100),columnAlign2=('left', 'left'))
        self.chain = cmds.checkBoxGrp(label='Is Chain: ', value1=False,columnWidth2=(70, 100),columnAlign2=('left', 'left'))
        
        cmds.columnLayout(adjustableColumn=True, columnAlign='right', rs=15)
        self.JointCreateBtn = cmds.button(label='Create Joints!', command=self.makeJoints, align='right')
    
    
        cmds.showWindow()
        cmds.window(self.window, edit=True, widthHeight=self.size)
    
    def makeJoints(self, *args):
        
        name = cmds.textFieldGrp(self.jointName, query=True, text=True)
        radius = cmds.floatFieldGrp(self.radius, query=True, value=True)
        orient = cmds.checkBoxGrp(self.orient, query=True, value1=True)
        chain = cmds.checkBoxGrp(self.chain, query=True, value1=True)
        
        sel = cmds.ls(selection=True, flatten=True)
        
        for i in sel :
            pos = cmds.xform(i, query=True, worldSpace=True, translation=True)
            
            if chain==False:
               cmds.select(clear=True) 
            
            
            cmds.joint(name=name+"_"+(str(sel.index(i)+1)),radius=radius[0],
                p=(pos[0],pos[1],pos[2]), absolute=True, o=(0,0,0))
        
        
                                 
myWindow = MR_Window()
