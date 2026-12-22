S={}
S['appendix']="""His pain starts at the belly button. But his appendix is down here. So why does it hurt in the wrong place?
Look inside. The appendix is a small tube, with one way out. Block it, and it swells.
It stretches. And its nerves start shouting. But they don't give the exact spot. They plug into the spine at T ten, the same level as the belly button. So the brain says... it hurts here.
Hours later, the swelling touches the wall of the belly. And that wall has its own nerves. Sharp ones. They know exactly where they are.
Now he points right here. And it hurts when he coughs.
So, did the appendix move? No. It never moved. A different nerve took over the call.
And don't wait for it to get obvious. After a day and a half, the risk of it bursting climbs.
Vague, in the middle. Then sharp, on the right. Same appendix."""
S['epidural']="""He hit his head. He got up. He walked away. So why is he dying?
Look under the bone, right here at the temple. An artery runs just inside it. When the bone cracked, the artery tore.
Now, every heartbeat pumps a little more blood between the skull and the brain. And the skull can't stretch. So something has to give.
At first, the brain copes. He talks. He laughs. He says he's fine. That calm gap is called the lucid interval. It can last minutes. It can last hours.
Then comes the headache. He vomits. He gets sleepy. And one pupil goes wide, and stays wide. The brain is being pushed down, onto the nerve that closes it.
So don't send him home to sleep it off. Scan him, now. The clot looks like a lens. A big one? The surgeon lets it out.
He got up and walked? Good. Now watch the clock."""
S['tension']="""Every breath he takes is killing him. How?
Look at his lung. There's a hole in it. And that hole has a flap. When he breathes in, air slips out into his chest. When he breathes out, the flap shuts.
So the air gets in. And it never gets out.
Breath after breath, the pressure climbs. First, the lung collapses. Then the heart gets shoved across. And the big veins that fill it get squeezed shut.
No blood in, so no blood out. His pressure falls. His neck veins stand up.
Someone says, get an X-ray. No. He doesn't have the time. Low pressure, and one silent side? You already know.
And don't ventilate him first. That just pumps the trap faster.
Let the air out. A needle, in the side of the chest. Fourth or fifth space. Hear that?
The heart fills again. Then a chest drain goes in. And now, every breath is saving him."""
S['heatstroke']="""He's forty one degrees, and he's confused. So why won't paracetamol cool him?
When you have a fever, your brain turns its own thermostat up. Paracetamol turns it back down.
But his thermostat is fine. He's been working in the sun, and the heat comes in faster than he can lose it. There is nothing for that tablet to turn down.
And while you wait for it? His brain is failing. His muscles are breaking down. Then his liver. Then his kidneys.
So cool him first. Right here, before the ambulance ride. Clothes off. Cold water, up to the neck. No tub? Spray him, and put a fan on him.
Stop at thirty nine, so you don't overshoot.
And don't wait for dry skin. He can still be sweating. Over forty, and confused? That's heat stroke.
Forty one degrees. Forget the tablet. Get the ice."""
S['anaphylaxis']="""One peanut, and her throat is closing. So why not an antihistamine?
Look inside her blood vessels. Mast cells are bursting open. They throw out histamine. And a lot more with it.
The vessels go wide, and they leak. Her lips swell. Her airway narrows. Her pressure drops.
Now, the antihistamine. It blocks one messenger, at one door. It helps the itch. But the swelling goes on. The leak goes on.
Adrenaline is different. It squeezes the vessels. It opens the airways. And it calms the cells that started all this.
Into the outer thigh, straight into the muscle. Half a milligram, for an adult. Now.
Lay her flat. Not better in five minutes? Give it again.
And don't send her home the moment she smiles. It can come back, hours later.
Just an itch? Antihistamine. Her throat, her breathing, her pressure? Adrenaline."""
S['cdiff']="""He took an antibiotic, and it gave him an infection. How?
Go inside his gut. It's crowded. Friendly bacteria, shoulder to shoulder. Not one free seat.
And in the corner, one spore. Fast asleep.
Then the antibiotic arrives. It clears the infection in his chest. But it clears his gut too. And the spore? It has armour. It doesn't even notice.
Now the place is empty. So it wakes up. It multiplies. And it sprays the wall with poison. Toxin A. Toxin B.
The wall weeps water. Yellow patches grow on it.
So is it just a side effect? One or two loose stools, maybe. Three or more in a day? Test for it.
Stop the first antibiotic, if you can. Give one that works inside the gut. And wash with soap and water, because alcohol gel won't kill a spore.
The antibiotic did its job. It just emptied the wrong room."""
S['glaucoma']="""Why can a dark room blind her?
Look at the front of her eye, from the side. Fluid is made here, behind the iris. It flows through the pupil, and it leaves through a drain, in this corner.
In her eye, that corner is narrow. She never knew.
Then the lights go down. Her pupil opens. The iris bunches up. And it plugs the drain.
But the tap is still running. So the pressure climbs. Normal is about fifteen. Hers? Sixty.
Her eye goes red, and hard as a stone. She sees rainbows around the lights. Her head pounds, and she vomits. So they scan her brain. But nobody checks her eye.
The pupil is stuck, half open. And whatever you do, don't dilate it. That pushes the plug in deeper.
Bring the pressure down. Drops, and acetazolamide. Then a laser makes a tiny hole in the iris. A new way out.
The lights go down again. And this time, the fluid gets through."""
if __name__=='__main__':
    import json
    for k,t in S.items():
        print(k,len(t.split()));json.dump(dict(name=k,text=t.replace('\n',' ') if 0 else t,mode='clone',seeds=[11,12]),open(f'/mnt/user-data/outputs/v/{k}.json','w'))
    json.dump(dict(name='dkatest',text=open('/home/claude/tts/n2.py').read().split('"""')[1],mode='clone',seeds=[11]),open('/mnt/user-data/outputs/v/a_flattest.json','w'))
