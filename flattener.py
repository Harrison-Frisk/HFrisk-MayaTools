import maya.cmds as cmds

class MR_Window(object):

    def __init__(self):
            self.window = "thisWindow"
            self.title = "Flatten Hiearchy"
            self.size = (450, 150)
            
            selection = cmds.ls(orderedSelection=True)
            descendants = cmds.listRelatives(selection[0], allDescendents=True, fullPath=True) or []
            
            
            
            if len(selection) == 2:
                validSel = True
            else:
                validSel = False
                errorMessage = '      Please select only two objects'
           
            isChild= False
            if validSel:   
                #### checking for valid hierarchy
                current = selection[1]
                loop = True
                while(loop):
                    parent = cmds.listRelatives(current,parent=True)
                    if parent:
                        siblings = cmds.listRelatives(parent[0], children=True)
                    else:
                        break
                
                    parentString = str(parent).replace("[","").replace("'","").replace("]","")
                    print("Checking parent: " + parentString)
                    if parentString == selection[0]:
                        isChild = True
                        loop = False
                        break    
                
                    for sib in siblings:
                        print("Checking sibling: "+sib)
                        if sib == selection[0]:
                            isChild=True
                            print('Found! ' + sib)
                            loop = False
                            break
                    current=parent
                    print('Target: ' + selection[0])
                errorMessage = '      First item must be higher parenting level than second item'
        
            if isChild:
                validSel = True
            else:
                validSel = False
                
            
            if validSel == True:
                masterParent = selection[0]
                bottom =  selection[1]

                
            if cmds.window(self.window, exists = True):
                cmds.deleteUI(self.window, window=True)
                
            self.window= cmds.window(self.window, title=self.title, widthHeight=self.size)
            
            cmds.columnLayout()
            cmds.text('    Flatten Hierachy?', h=25, align='left', font="boldLabelFont")
            
            if (validSel):
                cmds.text('    This will delete all empty groups in this chain',h=25,align='left')
                cmds.text('      Master Parent: ' + masterParent,h=25,align='left')
                cmds.text('      Bottom of chain: ' + bottom,h=25,align='left')
            else:
                cmds.text('      Invalid Selection',h=25,align='left')
                cmds.text(errorMessage,h=25,align='left')
            
            
            cmds.columnLayout(adjustableColumn=True,columnAlign='right',columnOffset=('left',15))
            
            if(validSel):
                self.confirmBtn = cmds.button(label='Okay', command=self.flatten, align='right', enable=True)
            else:
                self.confirmBtn = cmds.button(label='Invalid', command=self.flatten, align='right', enable=False)
                
            cmds.showWindow()
            cmds.window(self.window, edit=True, widthHeight=self.size)
            
    def flatten(self, *args):
        print('Execute')
        selection = cmds.ls(orderedSelection=True)
        current = selection[1]
        loop = True
        while(loop):
            thisParent = cmds.listRelatives(current,parent=True)
            targetParent = cmds.listRelatives(thisParent[0],parent=True)
            siblings = cmds.listRelatives(thisParent[0], children=True)
            parentSiblings = cmds.listRelatives(targetParent[0], children=True)
            targetParentString = str(targetParent[0]).replace("[","").replace("'","").replace("]","")
            print("This parent " +thisParent[0])
            print("Target parent " + targetParentString +"=" + selection[0])
            if targetParentString == selection[0]:
                loop = False
            for sib in parentSiblings:
                print("Checking parent siblings " + sib)
                if sib == selection[0]:
                    loop = False
            for sib in siblings:
                print("Moving: " + sib)
                cmds.parent(sib,targetParent[0])
                
        finalGroup = cmds.listRelatives(selection[0] ,children=True)
        for item in finalGroup:
            children = cmds.listRelatives(item, children=True)
            shapes = cmds.listRelatives(item, shapes=True)
        
            if not children and not shapes:
                cmds.delete(item)
                print("Deleting: " + item)
        cmds.deleteUI(self.window, window=True)
       
        
myWindow = MR_Window()