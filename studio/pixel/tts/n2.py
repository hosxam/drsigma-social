import torch,time,sys,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.bfloat16)
A="Male doctor in his mid thirties, warm low baritone, close to the microphone. Talks like a friend telling you a secret in the ward: relaxed, natural pauses, slightly raspy, curious and a little intense. Conversational, never an announcer."
T={'flat':"""His heart has stopped. The line is flat. So why is nobody shocking him?
In films, that's exactly what they do. But look inside.
Every beat starts here, with one tiny pacemaker. It fires, and the whole heart squeezes together.
Sometimes, that order breaks. Every fibre fires on its own. The heart shakes, but it pumps nothing. That's V.F.
A shock stops all of them, at once. And in that silence, the pacemaker can take over again.
But a flat line? Nothing is firing. There is nothing to stop. So a shock won't help him.
What will? Hands. Push hard, push fast, and you become his heart. Then adrenaline, as soon as you can. And every two minutes, check the rhythm.
Now it's shaking? Now, you shock.
Chaos? Shock it. Silence? Push.""",
'co':"""His oxygen says ninety six percent. So why is he suffocating?
Look at the probe. It shines a light through his finger, and counts the red cells that look full. But full of what? It can't tell.
So let's go inside. Every red cell has seats for oxygen.
Now, the heater in his room starts to leak. Carbon monoxide. No colour. No smell. It takes the oxygen's seat, and it won't let go.
So the blood looks full. The number looks fine. But his cells? Starving.
So don't trust the finger. Test the blood, with a co-oximeter. And give him pure oxygen, now. On room air, half the gas takes four and a half hours to leave. On pure oxygen? Ninety minutes.
Then ask one question. Does anyone else at home have a headache?
Ninety six percent. This time, it's true."""}
for k in T:
    t=time.time();torch.manual_seed(11);w,sr=m.generate_voice_design(text=T[k],language='English',instruct=A);sf.write(f'nar_{k}.wav',w[0],sr);print(k,len(w[0])/sr,time.time()-t,flush=True)
