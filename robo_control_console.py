import sys
import time

# =====================
# Robot Class
# =====================
class Robot:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.orientation = "N"  # N, E, S, W
        self.battery = 100
        self.log = []

    def status(self):
        return f"Position: ({self.x}, {self.y}) | Orientation: {self.orientation} | Battery: {self.battery}%"

    def add_log(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.log.append(f"[{timestamp}] {message}")

    def move_forward(self, steps=1):
        if self.battery <= 0:
            self.add_log("Battery empty! Cannot move.")
            return
        for _ in range(steps):
            if self.orientation == "N":
                self.y += 1
            elif self.orientation == "E":
                self.x += 1
            elif self.orientation == "S":
                self.y -= 1
            elif self.orientation == "W":
                self.x -= 1
            self.battery -= 5
            self.add_log(f"Moved 1 step -> ({self.x}, {self.y})")

    def move_backward(self, steps=1):
        if self.battery <= 0:
            self.add_log("Battery empty! Cannot move.")
            return
        for _ in range(steps):
            if self.orientation == "N":
                self.y -= 1
            elif self.orientation == "E":
                self.x -= 1
            elif self.orientation == "S":
                self.y += 1
            elif self.orientation == "W":
                self.x += 1
            self.battery -= 5
            self.add_log(f"Moved back 1 step -> ({self.x}, {self.y})")

    def turn_left(self):
        directions = ["N", "W", "S", "E"]
        idx = directions.index(self.orientation)
        self.orientation = directions[(idx + 1) % 4]
        self.add_log(f"Turned left -> {self.orientation}")

    def turn_right(self):
        directions = ["N", "E", "S", "W"]
        idx = directions.index(self.orientation)
        self.orientation = directions[(idx + 1) % 4]
        self.add_log(f"Turned right -> {self.orientation}")

    def read_ir_sensors(self):
        # Dummy sensor values (can be randomized or extended later)
        left, center, right = 0, 1, 0
        self.add_log(f"IR sensors read -> L:{left} C:{center} R:{right}")
        return left, center, right

    def get_log(self):
        return self.log


# =====================
# Console REPL
# =====================
def repl():
    robot = Robot()
    print("=== Virtual Robot Control Console ===")
    print("Type 'help' for commands. Robot starts at (0,0), facing North, battery 100%.")

    while True:
        cmd = input(">> ").strip().lower()

        if cmd == "help":
            print("Available commands:")
            print("  help         Show this help")
            print("  status       Show robot status (position, orientation, battery)")
            print("  move n       Move forward n steps (default n=1)")
            print("  back n       Move backward n steps (default n=1)")
            print("  left         Turn left (90 degrees)")
            print("  right        Turn right (90 degrees)")
            print("  sensors      Read IR sensors (left, center, right)")
            print("  log          Show action log")
            print("  save <file>  Save action log to file")
            print("  exit / quit  Exit console")

        elif cmd == "status":
            print(robot.status())

        elif cmd.startswith("move"):
            parts = cmd.split()
            steps = int(parts[1]) if len(parts) > 1 else 1
            robot.move_forward(steps)
            print(robot.status())

        elif cmd.startswith("back"):
            parts = cmd.split()
            steps = int(parts[1]) if len(parts) > 1 else 1
            robot.move_backward(steps)
            print(robot.status())

        elif cmd == "left":
            robot.turn_left()
            print(robot.status())

        elif cmd == "right":
            robot.turn_right()
            print(robot.status())

        elif cmd == "sensors":
            left, center, right = robot.read_ir_sensors()
            print(f"IR Sensors -> Left: {left}, Center: {center}, Right: {right}")

        elif cmd == "log":
            for entry in robot.get_log():
                print("-", entry)

        elif cmd.startswith("save"):
            parts = cmd.split()
            if len(parts) == 2:
                filename = parts[1]
                with open(filename, "w") as f:
                    for entry in robot.get_log():
                        f.write(entry + "\n")
                print(f"Log saved to {filename}")
            else:
                print("Usage: save <filename>")

        elif cmd in ["exit", "quit"]:
            print("Goodbye!")
            sys.exit(0)

        else:
            print("Unknown command. Type 'help' for the command list.")


# =====================
# Entry Point
# =====================
if __name__ == "__main__":
    repl()
