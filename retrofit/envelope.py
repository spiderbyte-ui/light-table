"""Check nominal reference models. Uses the sibling manual/cad STEP files if present."""
from build import *
def original():
    files=R.parent/'manual'/'cad'
    if (files/'B_Link_print_two.step').is_file():
        print('Loading original STEP solids')
        return tuple(cq.importers.importStep(str(files/(n+'.step'))) for n in ('A_PivotBase','B_Link_print_two','C_ElbowSpacer'))
    print('Constructing equivalent nominal original geometry')
    base=rect(-38,38,-28,28,0,6,7)
    for x in (-29,29):
        for y in (-19,19):base=cut(base,x,y,4.5)
    base=cut(base,0,0,4.5).cut(cq.Solid.makeCone(4.7,2.15,2.55,(0,0,0),(0,0,1)))
    bar=w(110,0).slot2D(240,20).extrude(6)
    return base,cut(cut(bar,0,0,4.5),220,0,4.5),w().circle(6.5).circle(2.25).extrude(10)
def scene(ps,old,powered=True):
    base,link,spacer=old
    fixed={'Base':base}
    lower={}
    upper={}
    # "lower" coordinates are relative to shoulder. "upper" starts at elbow.
    if powered:
        fixed['Bridge']=move(ps['P1_Bridge'],z=42)
        for x in (-29,29):
            for y in (-19,19):
                fixed[f'Post{x}y{y}']=w(x,y,6).circle(5).circle(2.25).extrude(36)
                fixed[f'BoltHead{x}y{y}']=disk(x,y,48,9.5,4)
        lower['Crank']=move(ps['P2_Crank'],z=57)
        lower['Arm1']=move(link,y=OFFSET,z=57)
        lower['Elbow']=move(ps['P3_Elbow'],x=L,z=57)
        for i,x in enumerate((0,L)):
            lower[f'M4Head{i}']=disk(x,OFFSET,54.5,8,2.5)
            lower[f'M4Nut{i}']=w(x,OFFSET,67).circle(4.5).circle(2.05).extrude(6)
            lower[f'M4Bar{i}']=disk(x,OFFSET,57,4,16)
        lower['Glide']=move(ps['P6_Glide'],L,0,1.5)
        lower['Pad']=disk(L,0,0,23,1.5)
        lower['Tape']=disk(L,0,26.5,23,.5)
        upper['Driver']=move(ps['P4_Driver'],z=76)
        upper['Keeper']=move(ps['P5_Keeper'],z=90)
        for k,(mount,drive,x,z) in enumerate([(fixed,lower,0,42),(lower,upper,L,61)]):
            mount[f'Motor{k}']=rect(x-21.15,x+21.15,-21.15,21.15,z-34,34,3)
            mount[f'Boss{k}']=w(x,0,z).circle(11).circle(2.51).extrude(2)
            drive[f'Shaft{k}']=disk(0,0,z,5,21)
            drive[f'Hub{k}']=w(0,0,z+10).circle(9.5).circle(2.505).extrude(5)
            for i,j in ((-15.5,-15.5),(-15.5,15.5),(15.5,-15.5),(15.5,15.5)):
                mount[f'MountHead{k}_{i}_{j}']=disk(x+i,j,z+6,6,3.5)
            for a,b in holes:drive[f'HubHead{k}_{a}_{b}']=disk(a,b,67 if k==0 else 80.8,5.8,3)
        H=84
    else:
        lower['Arm1']=move(link,z=6.8)
        lower['Spacer']=move(spacer,L,0,13.6)
        fixed['CenterScrew']=disk(0,0,0,4,20)
        fixed['CenterNut']=w(0,0,13.6).circle(4.05).circle(2.05).extrude(5)
        lower['ElbowScrew']=disk(L,0,6,4,35)
        upper['ElbowNut']=w(0,0,31.2).circle(4.05).circle(2.05).extrude(5)
        H=24.4
    upper['Arm2']=move(link,z=H)
    upper['Shoe']=move(ps['T1_Shoe'],L,0,H)
    upper['Plug']=move(ps['T2_Plug'],L,0,H)
    upper['Cap']=move(ps['T3_Slide'],L,0,H)
    upper['Magnet']=rect(L-6.35,L+6.35,-6.35,6.35,H+17.9,3.175)
    return fixed,lower,upper
def place(groups,angle=-90,turn=0):
    fixed,lower,upper=groups
    d=dict(fixed)
    for k,p in lower.items():d[k]=move(p,a=turn)
    for k,p in upper.items():d[k]=move(move(p,L,0,0,angle),a=turn)
    return d
def export_layout(groups,name):
    ass=cq.Assembly(name=name)
    c={'Arm1':(.02,.50,.46),'Arm2':(.96,.42,.08),'Base':(.1,.25,.37),'Magnet':(.87,.7,.15),'Motor0':(.16,.17,.21),'Motor1':(.16,.17,.21)}
    for k,p in place(groups).items():
        ass.add(p.val(),name=k.replace('-','M').replace('.','_'),color=cq.Color(*c.get(k,(.13,.24,.31) if k in ['Cap','Riser','Crank','Driver','Keeper','Shoe','Bridge','Elbow','Glide'] else (.6,.65,.68))))
    ass.save(str(R/(name+'.step')))
if __name__=='__main__':
    ps=parts()
    old=original()
    for state,n in ((False,'Hand_VIEW_ONLY'),(True,'Motors_VIEW_ONLY')):
        export_layout(scene(ps,old,state),n)
