import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
BV='/home/claude/px/mesh/bv.glb';H2='/home/claude/px/mesh/h2.glb'
L=[(H2,'left_ventricle|septum|right_ventricle','artery','lobe'),(H2,'cardiac_atrium','uterus','lobe'),(BV,'superior_vena|inferior_vena_cava_a|brachiocephalic_vein|cardiac_vein|coronary_sinus','vein','smooth'),(BV,'pulmonary_trunk|pulmonary_artery','spleen','smooth'),(BV,'ascending_aorta|aortic_arch|descending_aorta_a|subclavian_artery|common_carotid|brachiocephalic_artery','inflamed','smooth'),(BV,'coronary_artery|descending_artery|marginal','colon','smooth'),(BV,'pulmonary_vein','colon','smooth')]
o=[sprite(L,240,300,ext=.23,cen=(.012,.51,.02),yaw=y,pitch=p,aon=6) for y,p in((0,0),(-25,5),(-50,5),(-70,5),(30,5),(-50,25))]
show(o,'/home/claude/px/vid/closingpipe/w/t1.png',k=1)
