"""night.py: records the DrSigma voices only while Hossam is away from the PC.
Starts the recorder (worker.py) when ALL are true:
  - there are jobs waiting in jobs\
  - it is between START and END on the clock
  - nobody has touched the mouse or keyboard for IDLE_MIN minutes
Stops it at once (graphics card memory is freed) when the mouse or keyboard is touched, or the hours end.
A half-finished voice is simply recorded again next time. Create a file called PAUSE to keep it off, STOP_NIGHT to end it.
"""
import ctypes, glob, json, os, subprocess, time
from ctypes import wintypes

R = os.path.dirname(os.path.abspath(__file__))
os.chdir(R)
START, END, IDLE_MIN = 23, 11, 15
NOWIN = 0x08000000


class LII(ctypes.Structure):
    _fields_ = [("cbSize", wintypes.UINT), ("dwTime", wintypes.DWORD)]


def idle_seconds():
    i = LII()
    i.cbSize = ctypes.sizeof(i)
    ctypes.windll.user32.GetLastInputInfo(ctypes.byref(i))
    return ((ctypes.windll.kernel32.GetTickCount() - i.dwTime) & 0xFFFFFFFF) / 1000


def log(*a):
    with open("night.log", "a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + " ".join(map(str, a)) + "\n")


def night():
    h = time.localtime().tm_hour
    return h >= START or h < END


def awake(on):  # keep Windows from sleeping while recording; the screen may still turn off
    ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | (1 if on else 0))


env = dict(os.environ)
for k, v in dict(HF_HOME=r"cache\hf", TORCH_HOME=r"cache\torch", TMP="tmp", TEMP="tmp", UV_CACHE_DIR=r"cache\uv").items():
    env[k] = os.path.join(R, v)
env["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
p = None
log("night watcher on, hours", START, "to", END, "idle minutes", IDLE_MIN)
while not os.path.exists("STOP_NIGHT"):
    jobs = glob.glob("jobs/*.json")
    idle = idle_seconds()
    paused = os.path.exists("PAUSE")
    if p is None:
        if jobs and night() and not paused and idle > IDLE_MIN * 60:
            p = subprocess.Popen([r"env\Scripts\python.exe", "worker.py"], cwd=R, env=env, creationflags=NOWIN)
            awake(True)
            log("start,", len(jobs), "waiting")
    else:
        why = None
        if p.poll() is not None:
            why = "recorder ended"
        elif idle < 5:
            why = "you are back"
        elif not night():
            why = "hours over"
        elif paused:
            why = "paused"
        elif not jobs:
            why = "all recorded"
        if why:
            subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True, creationflags=NOWIN)
            p = None
            awake(False)
            log("stop:", why + ",", len(glob.glob("jobs/*.json")), "left")
    time.sleep(2)
if p:
    subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True, creationflags=NOWIN)
log("night watcher off")
