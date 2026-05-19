import asyncio
import threading
import tkinter as tk
from tkinter import messagebox

from mavsdk import System


# ---------------- MAVSDK BACKEND ---------------- #

class DroneController:
    def __init__(self):
        self.loop = asyncio.new_event_loop()
        self.drone = System()

        self.thread = threading.Thread(
            target=self.start_loop,
            daemon=True
        )
        self.thread.start()

    def start_loop(self):
        asyncio.set_event_loop(self.loop)
        self.loop.run_forever()

    async def connect_drone(self):
        await self.drone.connect(system_address="udp://:14540")

        print("Waiting for drone connection...")

        async for state in self.drone.core.connection_state():
            if state.is_connected:
                print("Drone connected!")
                return True

    def connect(self):
        future = asyncio.run_coroutine_threadsafe(
            self.connect_drone(),
            self.loop
        )
        return future.result()

    async def set_pid_params_async(self, params):
        for param_name, value in params.items():
            await self.drone.param.set_param_float(param_name, value)
            print(f"Set {param_name} = {value}")

    def set_pid_params(self, params):
        future = asyncio.run_coroutine_threadsafe(
            self.set_pid_params_async(params),
            self.loop
        )
        return future.result()

    async def arm_async(self):
        await self.drone.action.arm()

    def arm(self):
        future = asyncio.run_coroutine_threadsafe(
            self.arm_async(),
            self.loop
        )
        return future.result()

    async def takeoff_async(self):
        await self.drone.action.takeoff()

    def takeoff(self):
        future = asyncio.run_coroutine_threadsafe(
            self.takeoff_async(),
            self.loop
        )
        return future.result()

    async def land_async(self):
        await self.drone.action.land()

    def land(self):
        future = asyncio.run_coroutine_threadsafe(
            self.land_async(),
            self.loop
        )
        return future.result()


# ---------------- GUI ---------------- #

controller = DroneController()

root = tk.Tk()
root.title("PX4 PID Tuner")
root.geometry("450x700")


# ---------- Helper ---------- #

def create_param_input(frame, label_text, row, default_value=""):
    label = tk.Label(frame, text=label_text, font=("Arial", 11))
    label.grid(row=row, column=0, padx=10, pady=5)

    entry = tk.Entry(frame, width=10)
    entry.insert(0, default_value)
    entry.grid(row=row, column=1, padx=10, pady=5)

    return entry


def get_float_value(entry, field_name):
    value = entry.get().strip().replace(",", ".")

    if not value:
        raise ValueError(f"{field_name} is empty. Enter a number before applying PID.")

    try:
        return float(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a number, for example 0.15")


# ---------- Roll PID ---------- #

roll_frame = tk.LabelFrame(root, text="ROLL RATE PID", padx=10, pady=10)
roll_frame.pack(fill="x", padx=10, pady=10)

roll_p = create_param_input(roll_frame, "P", 0, "0.12")
roll_i = create_param_input(roll_frame, "I", 1, "0.16")
roll_d = create_param_input(roll_frame, "D", 2, "0.002")


# ---------- Pitch PID ---------- #

pitch_frame = tk.LabelFrame(root, text="PITCH RATE PID", padx=10, pady=10)
pitch_frame.pack(fill="x", padx=10, pady=10)

pitch_p = create_param_input(pitch_frame, "P", 0, "0.12")
pitch_i = create_param_input(pitch_frame, "I", 1, "0.16")
pitch_d = create_param_input(pitch_frame, "D", 2, "0.002")


# ---------- Yaw PID ---------- #

yaw_frame = tk.LabelFrame(root, text="YAW RATE PID", padx=10, pady=10)
yaw_frame.pack(fill="x", padx=10, pady=10)

yaw_p = create_param_input(yaw_frame, "P", 0, "0.16")
yaw_i = create_param_input(yaw_frame, "I", 1, "0.08")
yaw_d = create_param_input(yaw_frame, "D", 2, "0.000")


# ---------- Throttle PID ---------- #

throttle_frame = tk.LabelFrame(root, text="THROTTLE / Z VELOCITY PID", padx=10, pady=10)
throttle_frame.pack(fill="x", padx=10, pady=10)

throttle_p = create_param_input(throttle_frame, "P", 0, "0.80")
throttle_i = create_param_input(throttle_frame, "I", 1, "0.20")
throttle_d = create_param_input(throttle_frame, "D", 2, "0.00")


# ---------- Status ---------- #

status_label = tk.Label(
    root,
    text="Disconnected",
    fg="red",
    font=("Arial", 12)
)
status_label.pack(pady=10)


# ---------- Functions ---------- #

def connect_drone():
    try:
        controller.connect()
        status_label.config(text="Connected", fg="green")
        messagebox.showinfo("Success", "Connected to PX4!")
    except Exception as e:
        messagebox.showerror("Connection Error", str(e))


def apply_pid():
    try:
        params = {
            "MC_ROLLRATE_P": get_float_value(roll_p, "Roll P"),
            "MC_ROLLRATE_I": get_float_value(roll_i, "Roll I"),
            "MC_ROLLRATE_D": get_float_value(roll_d, "Roll D"),

            "MC_PITCHRATE_P": get_float_value(pitch_p, "Pitch P"),
            "MC_PITCHRATE_I": get_float_value(pitch_i, "Pitch I"),
            "MC_PITCHRATE_D": get_float_value(pitch_d, "Pitch D"),

            "MC_YAWRATE_P": get_float_value(yaw_p, "Yaw P"),
            "MC_YAWRATE_I": get_float_value(yaw_i, "Yaw I"),
            "MC_YAWRATE_D": get_float_value(yaw_d, "Yaw D"),

            "MPC_Z_VEL_P_ACC": get_float_value(throttle_p, "Throttle P"),
            "MPC_Z_VEL_I_ACC": get_float_value(throttle_i, "Throttle I"),
            "MPC_Z_VEL_D_ACC": get_float_value(throttle_d, "Throttle D"),
        }

        controller.set_pid_params(params)

        messagebox.showinfo(
            "Success",
            "PID values updated successfully!"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


def arm_drone():
    try:
        controller.arm()
        messagebox.showinfo("Success", "Drone Armed")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def takeoff_drone():
    try:
        controller.takeoff()
        messagebox.showinfo("Success", "Takeoff Initiated")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def land_drone():
    try:
        controller.land()
        messagebox.showinfo("Success", "Landing Initiated")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------- Buttons ---------- #

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

connect_btn = tk.Button(
    button_frame,
    text="Connect",
    width=12,
    command=connect_drone
)
connect_btn.grid(row=0, column=0, padx=5, pady=5)

apply_btn = tk.Button(
    button_frame,
    text="Apply PID",
    width=12,
    command=apply_pid
)
apply_btn.grid(row=0, column=1, padx=5, pady=5)

arm_btn = tk.Button(
    button_frame,
    text="Arm",
    width=12,
    command=arm_drone
)
arm_btn.grid(row=1, column=0, padx=5, pady=5)

takeoff_btn = tk.Button(
    button_frame,
    text="Takeoff",
    width=12,
    command=takeoff_drone
)
takeoff_btn.grid(row=1, column=1, padx=5, pady=5)

land_btn = tk.Button(
    button_frame,
    text="Land",
    width=12,
    command=land_drone
)
land_btn.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()
