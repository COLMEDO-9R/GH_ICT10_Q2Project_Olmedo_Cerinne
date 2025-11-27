# main.py
from pyscript import display, document

# ---------- GWA CALCULATOR ----------
def compute_gwa(e):
    try:
        g1 = float(document.getElementById('grade1').value)
        g2 = float(document.getElementById('grade2').value)
        g3 = float(document.getElementById('grade3').value)
        g4 = float(document.getElementById('grade4').value)
        g5 = float(document.getElementById('grade5').value)

        gwa = (g1 + g2 + g3 + g4 + g5) / 5
        display(f'🌙 Your GWA is {gwa:.2f} 🌙', target="output")
    except Exception:
        display("⚠️ Please enter valid numbers in all fields ⚠️", target="output")

# ---------- SCHOOL CLUBS ----------
clubs = {
    
    "Science Club": "The Science Club is a place for curious minds who love exploring the world of STEM. Members conduct experiments, learn about biology, chemistry, and physics, and even work on robotics and technology projects. It's a fun and educational way to discover how science works in everyday life.",
    "Arts Club": "The Arts Club welcomes students who enjoy expressing themselves through visual creativity. Members paint, sketch, sculpt, and work on various crafts, learning techniques and sharing ideas. It's a space to develop artistic skills while having fun with fellow art enthusiasts.",
    "Music Club": "The Music Club is for students who love singing, playing instruments, and performing. Members practice together, learn new songs, and participate in school events and competitions. It’s a great way to improve musical skills and enjoy the joy of performing as a group.",
    "Sports Club": "The Sports Club encourages students to stay active and enjoy team sports. Members participate in basketball, volleyball, and other fitness activities while learning teamwork, discipline, and sportsmanship. It’s a fun way to stay healthy and make new friends."

}

def show_club(e):
    name = document.getElementById('club').value
    info = clubs.get(name, "Club not found.")
    display(info, target="clubOutput")

