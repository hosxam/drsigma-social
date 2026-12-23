import numpy as np
COLS=(-.80,0.,.80);ROWS=(1.15,.25,-.65,-1.55);ZW=-2.35;CY,CP,P0=-8,25,130;CEN=(0.,.05,.25);FY=-.30
SEATS=[(r,c) for r in(3,2,1,0) for c in(0,2,1)]          # painted back to front
LOOK={(0,1):0,(0,0):1,(0,2):4,(1,0):2,(1,1):3,(1,2):5,(2,0):7,(2,1):6,(2,2):8,(3,0):10,(3,1):9,(3,2):11}
SICK={(0,1),(0,2),(1,0),(1,1),(2,2),(3,0)};assert len(SICK)*2==len(SEATS)==12
pos=lambda r,c:np.array([COLS[c]+.10*(ROWS[r]-1.15),0.,ROWS[r]])
