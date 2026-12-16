import sys, os, json, platform, subprocess, webbrowser
from pathlib import Path
from PySide6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, QPointF
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import *

APP_NAME = "JARVIX AIM OPTIMIZER"
CHANNEL_URL = "https://www.youtube.com/@Jarvix_officials"
APP_PASSWORD = "9233"  # Demo-only gate, not secure authentication.
DATA = Path.home() / ".jarvix_aim_optimizer.json"

def load_data():
    try: return json.loads(DATA.read_text(encoding="utf-8"))
    except Exception: return {"profile":"Balanced", "dpi":"800", "fps":"60", "note":""}

def save_data(data):
    try:
        DATA.write_text(json.dumps(data, indent=2), encoding="utf-8")
        return True
    except Exception: return False

class Particles(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.points=[(i*79%820, i*131%820, 1+i%3) for i in range(32)]
        self.t=0
        self.timer=QTimer(self); self.timer.timeout.connect(self.step); self.timer.start(60)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
    def step(self):
        self.t += 1
        w=max(1,self.width()); h=max(1,self.height())
        self.points=[((x+(i%3)-1)%w,(y-1-i%2)%h,r) for i,(x,y,r) in enumerate(self.points)]
        self.update()
    def paintEvent(self,e):
        p=QPainter(self); p.setRenderHint(QPainter.Antialiasing); p.setPen(Qt.NoPen)
        for i,(x,y,r) in enumerate(self.points):
            p.setBrush(QColor(255,45,60,55+(self.t+i*13)%110))
            p.drawEllipse(QPointF(x,y),r,r)

class Panel(QFrame):
    def __init__(self,title,body=""):
        super().__init__(); self.setObjectName("panel")
        self.box=QVBoxLayout(self); self.box.setContentsMargins(15,13,15,13); self.box.setSpacing(7)
        h=QLabel(title.upper()); h.setObjectName("panelTitle"); self.box.addWidget(h)
        if body:
            b=QLabel(body); b.setObjectName("muted"); b.setWordWrap(True); self.box.addWidget(b)

class Main(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle(APP_NAME); self.setFixedSize(850,850)
        self.data=load_data(); self.stack=QStackedWidget(); self.setCentralWidget(self.stack); self.setStyleSheet(STYLE)
        self.loading_page(); self.login_page(); self.dashboard_page(); self.stack.setCurrentIndex(0)
        QTimer.singleShot(150,self.begin_load)
    def label(self,s,obj=None):
        x=QLabel(s); x.setAlignment(Qt.AlignCenter)
        if obj: x.setObjectName(obj)
        return x
    def loading_page(self):
        p=QWidget(); l=QVBoxLayout(p); l.setContentsMargins(70,100,70,100); l.addStretch()
        l.addWidget(self.label("◈","logo")); l.addWidget(self.label("JARVIX","brand"))
        l.addWidget(self.label("PRO GAMING EDITION  •  VERSION 2.0","muted"))
        self.bar=QProgressBar(); self.bar.setTextVisible(False); self.bar.setFixedHeight(12); l.addSpacing(25); l.addWidget(self.bar)
        self.loadtext=self.label("INITIALIZING GAMING INTERFACE...","muted"); l.addWidget(self.loadtext); l.addStretch()
        self.stack.addWidget(p)
    def begin_load(self):
        self.n=0; self.lt=QTimer(self); self.lt.timeout.connect(self.load_step); self.lt.start(25)
    def load_step(self):
        self.n=min(100,self.n+2); self.bar.setValue(self.n)
        if self.n==100:
            self.lt.stop(); self.loadtext.setText("SYSTEM READY"); webbrowser.open(CHANNEL_URL); self.stack.setCurrentIndex(1)
    def login_page(self):
        p=QWidget(); l=QVBoxLayout(p); l.setContentsMargins(90,110,90,110); l.addStretch()
        l.addWidget(self.label("◈","logo")); l.addWidget(self.label("ACCESS TERMINAL","brand"))
        l.addWidget(self.label("ENTER YOUR ACCESS CODE","muted"))
        self.pw=QLineEdit(); self.pw.setPlaceholderText("Password"); self.pw.setEchoMode(QLineEdit.Password)
        self.pw.returnPressed.connect(self.unlock); l.addSpacing(20); l.addWidget(self.pw)
        b=QPushButton("UNLOCK DASHBOARD"); b.clicked.connect(self.unlock); l.addWidget(b)
        self.err=self.label(""); self.err.setObjectName("error"); l.addWidget(self.err); l.addStretch()
        self.stack.addWidget(p)
    def unlock(self):
        if self.pw.text()==APP_PASSWORD: self.pw.clear(); self.stack.setCurrentIndex(2)
        else: self.err.setText("ACCESS DENIED — TRY AGAIN"); self.pw.selectAll()
    def dashboard_page(self):
        p=QWidget(); base=QVBoxLayout(p); base.setContentsMargins(22,17,22,17); base.setSpacing(11)
        head=QHBoxLayout(); brand=QLabel("◈  JARVIX"); brand.setObjectName("topBrand"); head.addWidget(brand); head.addStretch()
        st=QLabel("● SYSTEM ONLINE"); st.setObjectName("status"); head.addWidget(st); base.addLayout(head)
        hero=QLabel("AIM OPTIMIZER"); hero.setObjectName("hero"); base.addWidget(hero)
        sub=QLabel("PRO GAMING CONTROL CENTER  /  FREE FIRE • BLUESTACKS"); sub.setObjectName("muted"); base.addWidget(sub)
        self.nav=QHBoxLayout(); self.pages=QStackedWidget()
        builders=[self.overview,self.aim_lab,self.bluestacks,self.system]
        for i,(name,fn) in enumerate(zip(["OVERVIEW","AIM LAB","BLUESTACKS","SYSTEM"],builders)):
            b=QPushButton(name); b.setObjectName("navButton"); b.clicked.connect(lambda checked=False,j=i:self.switch(j))
            self.nav.addWidget(b); self.pages.addWidget(fn())
        base.addLayout(self.nav); base.addWidget(self.pages,1)
        foot=QHBoxLayout(); foot.addWidget(QLabel("JARVIX PRO  •  V2.0")); foot.addStretch()
        yt=QPushButton("YOUTUBE CHANNEL"); yt.clicked.connect(lambda:webbrowser.open(CHANNEL_URL)); foot.addWidget(yt); base.addLayout(foot)
        self.stack.addWidget(p); self.switch(0)
    def switch(self,i):
        self.pages.setCurrentIndex(i)
        for n in range(self.nav.count()):
            b=self.nav.itemAt(n).widget(); b.setProperty("active",n==i); b.style().unpolish(b); b.style().polish(b)
        w=self.pages.currentWidget(); effect=QGraphicsOpacityEffect(w); w.setGraphicsEffect(effect)
        anim=QPropertyAnimation(effect,b"opacity",self); anim.setDuration(230); anim.setStartValue(.2); anim.setEndValue(1); anim.setEasingCurve(QEasingCurve.OutCubic); anim.start(); self.anim=anim
    def overview(self):
        p=QWidget(); l=QVBoxLayout(p); l.setSpacing(10)
        l.addWidget(Panel("Welcome to JARVIX PRO","A gaming setup companion for Free Fire on BlueStacks. Improve consistency with sensible settings and practice—not cheats."))
        g=QGridLayout()
        g.addWidget(Panel("AIM CONTROL","Save personal sensitivity notes and keep your setup consistent."),0,0)
        g.addWidget(Panel("MOUSE SETUP","Record your preferred DPI and review Windows pointer settings."),0,1)
        g.addWidget(Panel("EMULATOR","Choose a stable frame-rate target and review BlueStacks controls."),1,0)
        g.addWidget(Panel("PC INFORMATION",f"OS: {platform.system()} {platform.release()}\\nArchitecture: {platform.machine()}"),1,1)
        l.addLayout(g); self.profile_status=QLabel("ACTIVE PROFILE: "+self.data.get("profile","Balanced").upper()); self.profile_status.setObjectName("status"); l.addWidget(self.profile_status)
        b=QPushButton("RUN OPTIMIZATION CHECK"); b.setMinimumHeight(48); b.clicked.connect(self.check); l.addWidget(b)
        self.checkmsg=QLabel("No system changes have been made."); self.checkmsg.setObjectName("muted"); self.checkmsg.setWordWrap(True); l.addWidget(self.checkmsg); l.addStretch(); return p
    def check(self):
        self.checkmsg.setText("CHECK COMPLETE: Review AIM LAB, BLUESTACKS and SYSTEM tabs. No registry edits or game modifications were made.")
        QMessageBox.information(self,"JARVIX check","Your setup checklist is ready. No headshot guarantee or game modification is provided.")
    def aim_lab(self):
        p=QWidget(); l=QVBoxLayout(p)
        l.addWidget(Panel("Aim consistency","There is no universal sensitivity that guarantees headshots. Use a repeatable setup and adjust gradually based on comfort and control."))
        panel=Panel("PERSONAL PROFILE","Save setup reminders locally. These values are notes only; they are not applied to the game.")
        row=QHBoxLayout(); row.addWidget(QLabel("Profile")); self.profile=QComboBox(); self.profile.addItems(["Balanced","Precision","Fast Movement","Custom"]); self.profile.setCurrentText(self.data.get("profile","Balanced")); row.addWidget(self.profile); panel.box.addLayout(row)
        row=QHBoxLayout(); row.addWidget(QLabel("Mouse DPI note")); self.dpi=QComboBox(); self.dpi.addItems(["400","800","1200","1600","Custom / unknown"]); self.dpi.setCurrentText(self.data.get("dpi","800")); row.addWidget(self.dpi); panel.box.addLayout(row)
        self.note=QLineEdit(self.data.get("note","")); self.note.setPlaceholderText("Optional sensitivity note"); panel.box.addWidget(self.note)
        save=QPushButton("SAVE MY PROFILE"); save.clicked.connect(self.save_profile); panel.box.addWidget(save); l.addWidget(panel)
        l.addWidget(Panel("PRACTICE ROUTINE","1. Warm up with smooth tracking.\\n2. Practise controlled crosshair placement.\\n3. Change one setting at a time.\\n4. Test over several sessions.\\n5. Keep notes so you can return to a comfortable setup."))
        l.addWidget(Panel("FAIR PLAY","No auto-aim, macros, recoil scripts, memory editing, DLL injection, or game-file modification.")); l.addStretch(); return p
    def save_profile(self):
        self.data.update({"profile":self.profile.currentText(),"dpi":self.dpi.currentText(),"note":self.note.text()})
        if save_data(self.data):
            self.profile_status.setText("ACTIVE PROFILE: "+self.profile.currentText().upper())
            QMessageBox.information(self,"Saved","Your profile notes were saved locally.")
        else: QMessageBox.warning(self,"Error","Could not save profile notes.")
    def bluestacks(self):
        p=QWidget(); l=QVBoxLayout(p)
        l.addWidget(Panel("BlueStacks performance checklist","• Enable virtualization if supported.\\n• Allocate CPU/RAM within your PC's available resources.\\n• Choose an FPS target your PC can maintain smoothly.\\n• Update BlueStacks and graphics drivers.\\n• Review mouse-look and fire-button mappings in Controls.\\n• Test one change at a time."))
        row=QHBoxLayout(); row.addWidget(QLabel("FPS preference note")); self.fps=QComboBox(); self.fps.addItems(["30","60","90","120","Auto / depends on PC"]); self.fps.setCurrentText(self.data.get("fps","60")); row.addWidget(self.fps); l.addLayout(row)
        b=QPushButton("SAVE FPS PREFERENCE"); b.clicked.connect(self.save_fps); l.addWidget(b)
        b=QPushButton("OPEN BLUESTACKS"); b.clicked.connect(self.launch_bs); l.addWidget(b)
        l.addWidget(Panel("NOTE","FPS selection is a reminder only. Use BlueStacks' own settings to change emulator performance.")); l.addStretch(); return p
    def save_fps(self):
        self.data["fps"]=self.fps.currentText()
        if save_data(self.data): QMessageBox.information(self,"Saved","FPS preference note saved.")
        else: QMessageBox.warning(self,"Error","Could not save preference.")
    def launch_bs(self):
        paths=[Path(os.environ.get("PROGRAMFILES","C:/Program Files"))/"BlueStacks_nxt"/"HD-Player.exe",Path(os.environ.get("PROGRAMFILES","C:/Program Files"))/"BlueStacks"/"HD-Player.exe"]
        for x in paths:
            if x.exists():
                subprocess.Popen([str(x)]); return
        QMessageBox.information(self,"Not found","BlueStacks was not found in common folders. Open it from the Start menu.")
    def system(self):
        p=QWidget(); l=QVBoxLayout(p)
        l.addWidget(Panel("PC INFORMATION",f"Operating system: {platform.platform()}\\nArchitecture: {platform.machine()}\\nPython runtime: {platform.python_version()}"))
        b=QPushButton("OPEN WINDOWS MOUSE SETTINGS"); b.clicked.connect(lambda:open_setting("ms-settings:mousetouchpad")); l.addWidget(b)
        b=QPushButton("OPEN POWER SETTINGS"); b.clicked.connect(lambda:open_setting("ms-settings:powersleep")); l.addWidget(b)
        l.addWidget(Panel("PROFILE BACKUP","Your profile notes are stored in .jarvix_aim_optimizer.json inside your Windows user folder. Copy this file to back up; restore it while the app is closed."))
        l.addWidget(Panel("REGISTRY SAFETY","This version makes no registry edits. Registry tweaks can affect Windows stability and input behavior. Use restore points before manual system-level changes.")); l.addStretch(); return p

def open_setting(uri):
    try: os.startfile(uri)
    except Exception: QMessageBox.information(None,"Windows settings",f"Open manually: {uri}")

STYLE="""
QMainWindow,QWidget{background:#09090e;color:#f4f4f6;font-family:'Segoe UI';font-size:10pt}
QLabel#logo{color:#ff3545;font-size:58pt;font-weight:900}
QLabel#brand{color:white;font-size:31pt;font-weight:900;letter-spacing:5px}
QLabel#topBrand{color:#ff3d4b;font-size:18pt;font-weight:900}
QLabel#hero{color:white;font-size:30pt;font-weight:900;letter-spacing:2px}
QLabel#muted{color:#a0a0ac;font-size:9pt}
QLabel#status{color:#ff5964;font-size:9pt;font-weight:900}
QLabel#panelTitle{color:#ff4b59;font-size:10pt;font-weight:900;letter-spacing:1px}
QLabel#error{color:#ff5964;font-weight:800}
QFrame#panel{background:#15151d;border:1px solid #38232b;border-radius:12px}
QPushButton{background:#b51f2d;color:white;border:1px solid #ff4655;border-radius:8px;padding:11px 12px;font-weight:900}
QPushButton:hover{background:#e32c3d;border:1px solid #ff7881}
QPushButton:pressed{background:#74131c;padding-top:13px;padding-bottom:9px}
QPushButton#navButton{background:#17171f;border:1px solid #39313b;color:#bdbdc8;padding:10px 5px}
QPushButton#navButton[active="true"]{background:#42131c;border:1px solid #ff394a;color:white}
QLineEdit,QComboBox{background:#171720;border:1px solid #67303a;border-radius:7px;padding:9px;color:white}
QComboBox QAbstractItemView{background:#171720;color:white;selection-background-color:#a51d2a}
QProgressBar{background:#25252e;border:0;border-radius:6px}
QProgressBar::chunk{background:#f02f41;border-radius:6px}
"""

def main():
    app=QApplication(sys.argv); app.setApplicationName(APP_NAME)
    win=Main(); win.show()
    particles=Particles(win); particles.setGeometry(0,0,850,850); particles.lower()
    sys.exit(app.exec())

if __name__=="__main__": main()
