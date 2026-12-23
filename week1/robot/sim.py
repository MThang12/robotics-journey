"""Robot 2 bánh mô phỏng. Bạn KHÔNG cần đọc hay sửa file này, chỉ cần dùng hàm run()."""
import csv
import json
import math
import os
import random
import subprocess
import tempfile
from pathlib import Path

DT = 0.02            # mỗi bước mô phỏng (s)
WHEEL_BASE = 0.16    # khoảng cách 2 bánh (m)
RADIUS = 0.10        # bán kính thân robot (m)
MAX_SPEED = 0.5      # tốc độ tối đa của bánh (m/s)
ACCEL = 0.5          # bánh không đổi tốc độ tức thì được (m/s^2)
GOAL_RADIUS = 0.15   # tới gần cờ chừng này là đạt (m)
WORLD = (-2.5, 2.5, -1.75, 1.75)
MAX_TIME = 30.0
LOG_FILE = Path(__file__).with_name("hop_den.csv")


class Robot:
    """Những gì robot biết về bản thân tại thời điểm hiện tại."""

    def __init__(self, start):
        self.x, self.y, self.theta = start
        self.vL = self.vR = 0.0
        self.t = 0.0
        self.front = 400.0   # khoảng cách tới tường phía trước (cm)


def wrap(angle):
    """Đưa góc về khoảng -pi đến pi để robot luôn xoay theo hướng ngắn nhất."""
    return math.atan2(math.sin(angle), math.cos(angle))


def _front_cm(robot, wall_x):
    if wall_x is None or math.cos(robot.theta) < 0.1:
        return 400.0
    gap = (wall_x - robot.x) / math.cos(robot.theta) - RADIUS
    return max(0.0, min(400.0, gap * 100))


def _ramp(current, target):
    target = max(-MAX_SPEED, min(MAX_SPEED, target))
    step = ACCEL * DT
    return current + max(-step, min(step, target - current))


def _noisy_sensor():
    """Cảm biến nhiễu: dao động nhẹ, thỉnh thoảng có một số đo sai hẳn."""
    wait = 25

    def read(true_cm):
        nonlocal wait
        wait -= 1
        if wait <= 0:
            wait = random.randint(10, 60)
            return random.choice([3.0, 400.0])
        return max(0.0, true_cm + random.gauss(0, 0.7))

    return read


def simulate(control, goal=None, wall_x=None, start=(0.0, 0.0, 0.0), path=None, obstacles=(), noise=False):
    """Chạy mô phỏng, trả về (thành_công, thông_báo, danh_sách_trạng_thái).

    path: danh sách cờ phải đi qua theo thứ tự. obstacles: danh sách (x, y, bán_kính).
    """
    robot = Robot(start)
    goals = list(path) if path else ([goal] if goal else [])
    reached = 0
    max_time = MAX_TIME * 2 if path else MAX_TIME
    sensor = _noisy_sensor() if noise else (lambda cm: cm)
    gap = _front_cm(robot, wall_x)      # khoảng cách thật; robot chỉ thấy số đo của cảm biến
    robot.front = sensor(gap)
    frames = []
    stopped = 0.0
    while True:
        frames.append((robot.t, robot.x, robot.y, robot.theta, robot.vL, robot.vR, robot.front))
        for ox, oy, r in obstacles:
            if math.hypot(ox - robot.x, oy - robot.y) < r + RADIUS:
                return False, f"VA VẬT CẢN ở giây {robot.t:.1f}", frames
        if goals and math.hypot(goals[reached][0] - robot.x, goals[reached][1] - robot.y) < GOAL_RADIUS:
            reached += 1
            if reached == len(goals):
                what = f"Qua đủ {reached} cờ" if path else "Tới cờ"
                return True, f"{what} sau {robot.t:.1f} giây!", frames
        if wall_x is not None and gap <= 0:
            return False, f"ĐÂM TƯỜNG ở tốc độ {(robot.vL + robot.vR) / 2:.2f} m/s", frames
        if not (WORLD[0] < robot.x < WORLD[1] and WORLD[2] < robot.y < WORLD[3]):
            return False, "Robot chạy ra khỏi sân", frames
        stopped = stopped + DT if abs(robot.vL) + abs(robot.vR) < 0.001 else 0.0
        if stopped > 1.0:
            if wall_x is not None and 5 <= gap <= 15:
                return True, f"Dừng an toàn, cách tường {gap:.1f} cm!", frames
            if wall_x is not None:
                return False, f"Dừng cách tường {gap:.1f} cm, cần từ 5 đến 15 cm", frames
            return False, "Robot đứng yên, chưa tới cờ", frames
        if robot.t >= max_time:
            note = f", mới qua {reached}/{len(goals)} cờ" if path else ""
            return False, f"Hết {max_time:.0f} giây mà chưa xong{note}", frames

        command = control(robot)
        if not isinstance(command, (tuple, list)) or len(command) != 2:
            raise TypeError(f"control() phải trả về 2 số: return vL, vR (đang nhận: {command!r})")
        robot.vL = _ramp(robot.vL, float(command[0]))
        robot.vR = _ramp(robot.vR, float(command[1]))

        v = (robot.vR + robot.vL) / 2
        w = (robot.vR - robot.vL) / WHEEL_BASE
        robot.x += v * math.cos(robot.theta) * DT
        robot.y += v * math.sin(robot.theta) * DT
        robot.theta = wrap(robot.theta + w * DT)
        robot.t += DT
        gap = _front_cm(robot, wall_x)
        robot.front = sensor(gap)


def run(control, goal=None, wall_x=None, start=(0.0, 0.0, 0.0), title="Robot",
        path=None, obstacles=(), noise=False):
    """Chạy mô phỏng, ghi hộp đen, rồi mở trình duyệt để xem robot chạy."""
    ok, message, frames = simulate(control, goal, wall_x, start, path, obstacles, noise)

    with open(LOG_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["t", "x", "y", "v"])
        for t, x, y, _, vl, vr, _ in frames:
            writer.writerow([f"{t:.2f}", f"{x:.4f}", f"{y:.4f}", f"{(vl + vr) / 2:.4f}"])

    print(("THÀNH CÔNG: " if ok else "CHƯA ĐẠT: ") + message)

    data = {"ok": ok, "message": message, "title": title, "wall": wall_x,
            "goals": list(path) if path else ([goal] if goal else []), "obstacles": list(obstacles),
            "world": WORLD, "radius": RADIUS, "base": WHEEL_BASE, "goalRadius": GOAL_RADIUS,
            "dt": DT, "frames": [[round(n, 4) for n in f] for f in frames]}
    html = _PAGE.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    if not os.environ.get("ROBOT_NO_OPEN"):
        _show(html)


def _show(html):
    """Lưu trang xem lại vào thư mục tạm của Windows rồi mở bằng trình duyệt mặc định."""
    page = Path(tempfile.gettempdir()) / "robot_replay.html"
    try:
        temp = subprocess.run(["cmd.exe", "/c", "echo %TEMP%"], cwd="/mnt/c", capture_output=True,
                              text=True, check=True).stdout.strip()
        folder = subprocess.run(["wslpath", "-u", temp], capture_output=True, text=True, check=True).stdout.strip()
        page = Path(folder) / "robot_replay.html"
        page.write_text(html, encoding="utf-8")
        subprocess.run(["cmd.exe", "/c", "start", "", temp + "\\robot_replay.html"], cwd="/mnt/c", check=True)
    except (OSError, subprocess.CalledProcessError):
        page.write_text(html, encoding="utf-8")
        print("Không tự mở được trình duyệt. Hãy mở file này:", page)


_PAGE = """<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Robot</title>
<style>
body{margin:0;background:#17212b;color:#e8eef2;font:16px/1.5 system-ui,sans-serif}
main{max-width:960px;margin:0 auto;padding:20px 16px}
h1{font-size:22px;margin:0 0 12px}
canvas{width:100%;max-width:100vh;display:block;border-radius:8px;background:#f4f1e8}
#hud{display:flex;flex-wrap:wrap;gap:4px 24px;margin:12px 0;font-variant-numeric:tabular-nums}
#result{min-height:30px;font-size:20px;font-weight:600}
.ok{color:#6fdc9a}.bad{color:#ff9b85}
button{font:inherit;padding:8px 16px;margin:12px 8px 0 0;border:0;border-radius:6px;background:#f2b84b;color:#17212b;font-weight:600;cursor:pointer}
button:focus-visible{outline:3px solid #fff}
</style></head><body><main>
<h1 id="title"></h1>
<canvas id="c" width="1500" height="1050"></canvas>
<div id="hud"></div><div id="result" role="status"></div>
<button id="again">Chạy lại</button><button id="speed">Tốc độ: 1x</button>
</main><script>
const D=__DATA__,c=document.getElementById('c'),g=c.getContext('2d');
const [x0,x1,y0,y1]=D.world,S=c.width/(x1-x0);
const X=x=>(x-x0)*S,Y=y=>(y1-y)*S,el=id=>document.getElementById(id);
el('title').textContent=D.title;
let rate=1,pos=0,last=null;
function draw(i){
  const [t,x,y,th,vl,vr,front]=D.frames[i];
  g.clearRect(0,0,c.width,c.height);
  g.strokeStyle='#dcd6c6';g.lineWidth=2;
  for(let a=Math.ceil(x0*2)/2;a<=x1;a+=.5){g.beginPath();g.moveTo(X(a),0);g.lineTo(X(a),c.height);g.stroke()}
  for(let a=Math.ceil(y0*2)/2;a<=y1;a+=.5){g.beginPath();g.moveTo(0,Y(a));g.lineTo(c.width,Y(a));g.stroke()}
  if(D.wall!==null){g.fillStyle='#a4452f';g.fillRect(X(D.wall),0,c.width-X(D.wall),c.height)}
  for(const [a,b,r] of D.obstacles){g.fillStyle='#a4452f';g.beginPath();g.arc(X(a),Y(b),r*S,0,7);g.fill()}
  D.goals.forEach(([a,b],n)=>{g.fillStyle='rgba(46,139,87,.25)';g.beginPath();g.arc(X(a),Y(b),D.goalRadius*S,0,7);g.fill();
    g.strokeStyle='#2c3a45';g.lineWidth=6;g.beginPath();g.moveTo(X(a),Y(b));g.lineTo(X(a),Y(b)-90);g.stroke();
    g.fillStyle='#2e8b57';g.beginPath();g.moveTo(X(a),Y(b)-90);g.lineTo(X(a)+55,Y(b)-70);g.lineTo(X(a),Y(b)-50);g.fill();
    if(D.goals.length>1){g.fillStyle='#fff';g.font='bold 26px system-ui';g.fillText(n+1,X(a)+8,Y(b)-61)}});
  g.strokeStyle='#2f6fb3';g.lineWidth=6;g.lineJoin='round';g.beginPath();
  for(let k=0;k<=i;k++){const f=D.frames[k];k?g.lineTo(X(f[1]),Y(f[2])):g.moveTo(X(f[1]),Y(f[2]))}g.stroke();
  g.save();g.translate(X(x),Y(y));g.rotate(-th);
  g.fillStyle='#17212b';const w=D.base/2*S;
  g.fillRect(-18,-w-9,36,18);g.fillRect(-18,w-9,36,18);
  g.fillStyle='#f2b84b';g.beginPath();g.arc(0,0,D.radius*S*.8,0,7);g.fill();
  g.fillStyle='#17212b';g.beginPath();g.moveTo(D.radius*S,0);g.lineTo(4,-12);g.lineTo(4,12);g.fill();g.restore();
  const h=['Thời gian: '+t.toFixed(1)+' s','Bánh trái: '+vl.toFixed(2)+' m/s','Bánh phải: '+vr.toFixed(2)+' m/s'];
  if(D.wall!==null)h.push('Cảm biến trước: '+front.toFixed(0)+' cm');
  el('hud').replaceChildren(...h.map(s=>{const e=document.createElement('span');e.textContent=s;return e}));
  const done=i===D.frames.length-1;
  el('result').className=D.ok?'ok':'bad';
  el('result').textContent=done?(D.ok?'Thành công: ':'Chưa đạt: ')+D.message:'';
}
function tick(now){
  if(last!==null)pos+=(now-last)/1000*rate/D.dt;
  last=now;const end=D.frames.length-1,i=Math.min(Math.floor(pos),end);
  draw(i);if(i<end)requestAnimationFrame(tick);else last=null;
}
el('again').onclick=()=>{const idle=last===null;pos=0;if(idle)requestAnimationFrame(tick)};
el('speed').onclick=e=>{rate=rate===4?1:rate*2;e.target.textContent='Tốc độ: '+rate+'x'};
requestAnimationFrame(tick);
</script></body></html>"""
